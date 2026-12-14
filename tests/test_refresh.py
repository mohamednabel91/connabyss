"""Offline tests for refresh.py, the script that rewrites the auto parts of README.md and CONTRIBUTIONS.md."""
import json
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / ".github" / "scripts"))
import refresh  # noqa: E402


def prs(names):
    return [{"repo": f"o/{n}", "name": n, "number": i, "url": f"https://github.com/o/{n}/pull/{i}", "title": "t",
             "closed": f"2026-12-{30 - i:02d}"} for i, n in enumerate(names)]


@pytest.mark.parametrize("name,file", [(n, f) for n, (f, _) in refresh.PARTS.items()])
def test_every_part_has_its_markers_once_in_its_file(name, file):
    text = (ROOT / file).read_text(encoding="utf-8")
    assert text.count(f"<!-- auto:{name} -->") == 1 and text.count(f"<!-- /auto:{name} -->") == 1
    assert refresh.replace(text, name, "NEW").count("NEW") == 1


def test_readme_keeps_the_hidden_note_and_no_wall_of_links():
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "<!--\n*1 he says" in text
    assert len(re.findall(r"\]\(https?://", text)) < 30


def oeis_json(data, offset="1,2", number=343507):
    return json.dumps([{"number": number, "data": data, "offset": offset}])


def test_oeis_terms_counts_from_our_first_index_on():
    twelve = ",".join(str(i) for i in range(12))
    assert refresh.oeis_terms("A343507", 10, oeis_json(twelve)) == 3  # a(10), a(11), a(12)
    assert refresh.oeis_terms("A343507", 10, oeis_json(twelve + ",99")) == 4  # a new term approved
    assert refresh.oeis_terms("A343507", 10, json.dumps({"results": json.loads(oeis_json(twelve))})) == 3
    with pytest.raises(ValueError):
        refresh.oeis_terms("A343507", 10, oeis_json("1,2,3"))
    with pytest.raises(ValueError):
        refresh.oeis_terms("A343507", 10, oeis_json(twelve, number=1))


WALL = {"merged": 47, "projects": 25, "oeis_terms": 3, "pf": {"days": 16, "count": 8}}


def test_sun_img_is_one_line_and_its_address_changes_with_the_numbers():
    tag = refresh.sun_img(json.dumps(WALL))
    assert "\n" not in tag and tag.count("?v=47-25-16-3") == 2
    assert 'media="(max-width: 600px)"' in tag and "sun-phone.png" in tag and "sun.png" in tag
    assert refresh.sun_img(json.dumps({**WALL, "merged": 48})) != tag
    assert "?v=47-25-x-3" in refresh.sun_img(json.dumps({k: v for k, v in WALL.items() if k != "pf"}))


def test_sun_caption_is_one_small_line():
    cap = refresh.sun_caption(json.dumps(WALL))
    assert cap.startswith("<sub>") and cap.endswith("</sub>") and "\n" not in cap and len(cap) < 200


def test_merged_line_is_bold_count_linked_names_then_the_oeis_credits():
    line = refresh.merged_line(prs(["A", "A", "B", "C", "D", "E", "F", "G", "H"]))
    first, oeis = line.split("  \n")
    assert first.startswith("**9 PRs merged into 8 other projects**: [A](https://github.com/o/A/pull/0)")
    assert first.endswith(" · [and 2 more](CONTRIBUTIONS.md)") and first.count("](") == 7  # 6 names + the list
    assert oeis.startswith("**Credited in the OEIS** (the number-sequence encyclopedia): [A343507](https://oeis.org/A343507)") and "A402223" in oeis
    assert refresh.merged_line(prs(["A", "B"])).split("  \n")[0].endswith(" · [every one](CONTRIBUTIONS.md)")


def test_merged_line_names_the_biggest_projects_first_and_falls_back_to_newest():
    # 12-14 audit: the line named the newest projects (pldb, lumibot) and none of the big ones (LightRAG, RetroArch)
    p = prs(["new", "mid", "big"])
    stars = {"o/big": 40000, "o/mid": 900}
    assert refresh.merged_line(p, stars).index("[big]") < refresh.merged_line(p, stars).index("[mid]") \
        < refresh.merged_line(p, stars).index("[new]")
    assert refresh.merged_line(p, {}).index("[new]") < refresh.merged_line(p, {}).index("[big]")  # no stars: newest


def test_repo_stars_asks_in_short_queries_and_survives_a_dead_search(monkeypatch):
    asked = []
    def fake(url, token=False):
        q = refresh.urllib.parse.parse_qs(refresh.urllib.parse.urlparse(url).query)["q"][0]
        asked.append(q)
        if len(asked) == 2:
            raise OSError("down")
        return json.dumps({"items": [{"full_name": r[5:], "stargazers_count": 7} for r in q.split()]})
    monkeypatch.setattr(refresh, "fetch", fake)
    p = prs([f"project-number-{i:02d}" for i in range(30)])
    stars = refresh.repo_stars(p)
    assert len(asked) > 2 and all(len(q) <= 256 for q in asked)  # GitHub refuses longer search queries
    assert 0 < len(stars) < 30 and set(stars.values()) == {7}


def test_cards_are_one_line_each_linked_to_its_own_page_with_a_phone_swap():
    tag = refresh.cards_img(json.dumps(WALL))
    assert "\n" not in tag and tag.count("<a href=") == 6 and tag.count("<picture>") == 6
    for key, url, _ in refresh.CARDS:
        assert tag.count(f'<a href="{url}"><picture>') == 2  # once for desktops, once for phones
        assert tag.count(f"card-{key}.png?v=16") == 2
        assert f'srcset="{refresh.SUN}/card-{key}.png?v=16"' in tag  # the phone copy shows the card itself
    assert tag.count('width="33%"') == 3 and tag.count('width="100%"') == 3
    assert tag.count('media="(max-width: 600px)"') == 6 and tag.count("blank.png") == 6  # phones swap both ways
    # every picture a phone shows sits inside a link (the old stacked phone picture had none)
    assert "<picture>" not in tag.replace('"><picture>', "")
    assert "Unbroken 16 days." in tag and "…918212890625" in tag and "0.30000000000000004" in tag
    assert "Unbroken 1 day." in refresh.cards_img(json.dumps({**WALL, "pf": {"days": 1}}))
    none = refresh.cards_img(json.dumps({k: v for k, v in WALL.items() if k != "pf"}))
    assert "?v=x" in none and "Nobody has broken it yet." in none


def test_art_links_to_the_room_and_the_project_notes_sit_under_the_cards():
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    art = text[text.index("<!-- auto:art-img -->"):text.index("<!-- /auto:art-img -->")]
    assert "connabyss.github.io/room/" in art
    assert "art/art-phone.png" in art or "art/pen-phone.png" in art and 'media="(max-width: 600px)"' in art
    # 12-13: the "how they work" notes sit in plain view right under the cards they explain (as a fold far below,
    # "they" read as the robots; as a fold here, the ship gate measured its hidden text over the cards)
    notes = text[text.index("<!-- /auto:cards-img -->"):text.index("<!-- auto:shift-head -->")]
    assert "<details>" not in text and "can't see the end" in notes and "Bite" in notes and "OEIS A343507" in notes


def test_art_img_and_its_caption_and_its_address_changes_each_hour():
    # GitHub's phone app kept showing an old art picture (with a clipped caption) after the fix went live, 12-08;
    # the chart's right edge is "now", so a day-old copy would show a "now" that is hours stale
    tag = refresh.art_img(json.dumps({"now": "2026-12-08 13:30", "canvas_at": "2026-12-08T18:30:00Z"}))
    picture, caption = tag.split("\n")
    assert picture.count("?v=2026-12-08T18") == 2 and "art/pen.png" in picture and "art/pen-phone.png" in picture
    assert caption.startswith("<p><sub>") and "room/" in caption and "genome" not in caption and len(caption) < 260
    assert refresh.art_img(json.dumps({"now": "2026-12-08 14:30", "canvas_at": "2026-12-08T19:30:00Z"})) != tag
    assert refresh.art_img(json.dumps({"now": "2026-12-09 00:30"})).count("?v=2026-12-09T00") == 2
    assert "top = midnight" not in tag and "11 pm" not in tag


SHIFT = {"since": "2026-12-09T23:13:12Z", "at": "2026-12-10T23:13:12Z", "runs": 938, "failed": 2, "merged": 30,
         "repos": 6, "by_robots": 1, "robots": 56, "siege": {"loops": 25, "flagged": 0, "outside": 1, "days": 20},
         "hunt": {"cleared_to": 17890709825264, "issue": 127, "state": "running", "done": 17, "workers": 6}}


def test_shift_head_links_both_claims():
    head = refresh.shift_head(json.dumps({**WALL, "shift": SHIFT}))
    assert head == ("#### Behind it: one person and [56 robots](https://connabyss.github.io/room/). "
                    "[$0 in robot wages](CREW.md).")
    assert (ROOT / "CREW.md").exists()
    crew = (ROOT / "CREW.md").read_text(encoding="utf-8")
    assert "Claude plan" in crew  # "$0" is robot wages only; the page says what isn't free


def test_shift_img_links_every_number_to_its_receipt_with_a_phone_swap():
    tag = refresh.shift_img(json.dumps({**WALL, "shift": SHIFT}))
    caption, tiles = tag.split("\n\n")  # the key sits right above what it explains
    assert "\n" not in tiles and tiles.count("<a href=") == 8 and tiles.count("<picture>") == 8
    assert "<picture>" not in tiles.replace('"><picture>', "")  # every picture sits inside a link
    links = refresh.shift_links(SHIFT)
    for k in ("runs", "merged", "siege", "hunt"):
        assert tiles.count(f'<a href="{links[k]}"><picture>') == 2  # once for desktops, once for phones
        assert tiles.count(f"shift-{k}.png?v=2026-12-10T23") == 1
        assert tiles.count(f"shift-{k}-phone.png?v=2026-12-10T23") == 1
    assert tiles.count('width="25%"') == 4 and tiles.count('width="50%"') == 4
    # the merged tile opens exactly the search the number counted
    assert "merged%3A2026-12-09T23%3A13%3A12Z..2026-12-10T23%3A13%3A12Z" in links["merged"]
    assert "is%3Apublic" in links["merged"] and links["hunt"].endswith("/trawl/issues/127")
    assert "938 robot runs" in tiles and "1 merged by a robot" in tiles and "17,890,709,825,264" in tiles
    assert caption.startswith("<sub>") and "as of 23:13 UTC" in caption and " ET" not in caption and "night-shift" not in caption
    assert not re.search(r"(?<![\w/&])#\d", tag)  # no bare "#N" for GitHub to autolink


def test_shift_img_hire_link_only_once_the_kit_is_public_and_fewer_tiles_widen():
    hired = refresh.shift_img(json.dumps({**WALL, "shift": SHIFT}), hire=True)
    assert 'href="https://github.com/connabyss/night-shift">Hire the night shift' in hired
    bare = {k: v for k, v in SHIFT.items() if k not in ("siege", "hunt")}
    tag = refresh.shift_img(json.dumps({**WALL, "shift": bare}))
    assert tag.count('width="50%"') == 4 and "shift-hunt" not in tag and "shift-siege" not in tag


def test_is_public_reads_the_repo_and_says_no_when_it_cant(monkeypatch):
    monkeypatch.setattr(refresh, "fetch", lambda url, token=False: json.dumps({"private": False}))
    assert refresh.is_public(refresh.HIRE)
    monkeypatch.setattr(refresh, "fetch", lambda url, token=False: json.dumps({"private": True}))
    assert not refresh.is_public(refresh.HIRE)
    def gone(url, token=False):
        raise OSError("404")
    monkeypatch.setattr(refresh, "fetch", gone)
    assert not refresh.is_public(refresh.HIRE)


def test_et_hour_follows_daylight_time():
    assert refresh.et_hour("2026-12-10T23:13:12Z") == "6 PM ET"
    assert refresh.et_hour("2026-07-10T04:00:00Z") == "12 AM ET"
    assert refresh.et_hour("2026-07-10T16:59:00Z") == "12 PM ET"


def test_the_projects_come_first_and_the_robot_report_after():
    # 12-13 blind check: a stranger who opened on robot stats called them vanity and didn't follow; with something
    # to try up top, both judges would
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    assert text.startswith("### I build small languages and tools")
    # 12-14: the receipts (merged upstream, OEIS credits) sit right under the headline, before the cards
    assert text.index("auto:merged-line") < text.index("Finish an infinite loop") < text.index("auto:cards-img")
    assert text.index("auto:cards-img") < text.index("auto:shift-head")
    assert text.index("auto:shift-head") < text.index("auto:shift-img") < text.index("auto:art-img")


def test_every_auto_marker_in_the_readme_has_a_part():
    # PR 86 left PARTS empty by accident, and the marker test above passed with nothing to check
    for file in ("README.md", "CONTRIBUTIONS.md"):
        names = re.findall(r"<!-- auto:([\w-]+) -->", (ROOT / file).read_text(encoding="utf-8"))
        assert names and all(refresh.PARTS[n][0] == file for n in names)
    assert {"shift-head", "shift-img", "art-img", "cards-img", "merged-line", "sponsors", "merged-all"} <= set(refresh.PARTS)


def test_the_tiles_and_the_art_read_their_numbers_fresh_not_from_the_5_minute_raw_cache(monkeypatch):
    # 12-11: the heartbeat refreshed a minute after the wall pushed, raw served the old wall.json, and the tiles said
    # "as of 06:15 UTC" under a chart that said 06:44
    seen = []

    class Answer:
        def __init__(self, req):
            seen.append((req.full_url, req.get_header("Accept")))

        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

        def read(self):
            return b"{}"

    monkeypatch.setenv("GITHUB_TOKEN", "t")
    monkeypatch.setattr(refresh.urllib.request, "urlopen", lambda req, timeout=30: Answer(req))
    monkeypatch.setattr(refresh, "shift_head", lambda s: s)
    monkeypatch.setattr(refresh, "shift_img", lambda s, pub: s)
    monkeypatch.setattr(refresh, "cards_img", lambda s: s)
    monkeypatch.setattr(refresh, "art_img", lambda s: s)
    monkeypatch.setattr(refresh, "is_public", lambda repo: False)
    for name in ("shift-head", "shift-img", "cards-img", "art-img"):
        refresh.PARTS[name][1]()
    files = [u for u, _ in seen if "wall.json" in u or "art.json" in u]
    assert len(files) == 4
    assert all(u.startswith("https://api.github.com/repos/connabyss/connabyss/contents/") for u in files), files
    assert all(a == "application/vnd.github.raw" for u, a in seen if u in files)


def test_art_caption_link_sits_in_a_sentence():
    # a lone small link fails the tap-size check; inside a sentence it is exempt (WCAG 2.5.8)
    import re as _re
    text = _re.sub(r"<[^>]+>", "", refresh.ART_CAPTION)
    link = _re.search(r">([^<]+)</a>", refresh.ART_CAPTION).group(1)
    assert len(text.strip()) > len(link) + 10


def test_cards_come_in_the_order_the_lead_line_names_them():
    # 12-13 stranger read: the lead says loop, OEIS, "fixed" (PF, Trawl, Bite) but the cards ran Bite, PF, Trawl
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    lead = text[text.index("<!-- /auto:merged-line -->"):text.index("<!-- auto:cards-img -->")]  # the line right above the cards
    assert lead.index("infinite loop") < lead.index("OEIS") < lead.index("fixed")
    assert [k for k, _, _ in refresh.CARDS] == ["pf", "trawl", "bite"]


def test_hand_landed_pull_requests_count_once_so_the_profile_matches_the_repair_log():
    searched = [{"repo": "a/x", "name": "x", "number": 1, "url": "u", "closed": "2026-12-10T00:00:00Z", "title": "T"}]
    landed = json.dumps([
        {"date": "2026-12-05", "repo": "libretro/RetroArch", "pr": 20220, "title": "rtga: decode 16-bit colour",
         "url": "https://github.com/libretro/RetroArch/commit/22c363e73"},
        {"date": "2026-12-10", "repo": "a/x", "pr": 1, "title": "T", "url": "u"},  # already counted: not twice
    ])
    out = refresh.with_landed(searched, landed)
    assert [(p["repo"], p["number"]) for p in out] == [("a/x", 1), ("libretro/RetroArch", 20220)]
    assert out[1]["title"] == "Decode 16-bit colour" and out[1]["name"] == "RetroArch"
    assert refresh.merged_line(out).startswith("**2 PRs merged into 2 other projects**")


def _fake_github(prs, commits):
    """search -> the closed, unmerged pull requests; repos/R/commits -> commits[R] (an Exception is raised)."""
    import urllib.error
    calls = []

    def get(url, token=False):
        calls.append(url)
        if "/search/issues" in url:
            return json.dumps({"items": prs})
        repo = url.split("/repos/", 1)[1].split("/commits", 1)[0]
        got = commits.get(repo, [])
        if isinstance(got, Exception):
            raise got
        return json.dumps(got)
    return get, calls, urllib.error


def _pr(repo, n, title, created="2026-12-10T00:00:00Z"):
    return {"repository_url": f"https://api.github.com/repos/{repo}", "number": n, "title": title,
            "created_at": created}


def _commit(msg, sha="db3fad57f", date="2026-12-10T05:00:00Z"):
    return {"html_url": f"https://github.com/x/commit/{sha}", "commit": {"message": msg, "committer": {"date": date}}}


def test_a_fix_the_maintainer_landed_by_hand_counts_without_anyone_listing_it():
    # 12-14 sweep: RetroArch landed db3fad57f by hand (pull request 20279 shows closed) and the profile said 54
    get, calls, _ = _fake_github([_pr("libretro/RetroArch", 20279, "rbmp: decode 1-bit paletted BMPs")],
                                 {"libretro/RetroArch": [_commit("rbmp: decode 1-bit paletted BMPs\n\nbody")]})
    rows = refresh.landed_by_commit(get)
    assert rows == [{"date": "2026-12-10", "repo": "libretro/RetroArch", "pr": 20279,
                     "title": "rbmp: decode 1-bit paletted BMPs", "url": "https://github.com/x/commit/db3fad57f"}]
    assert "since=2026-12-10T00%3A00%3A00Z" in calls[1] and "author=connabyss" in calls[1]
    # listed in landed.json too: still counted once
    both = refresh.with_landed(refresh.with_landed([], json.dumps(rows)), json.dumps(rows))
    assert len(both) == 1


def test_a_closed_pull_request_without_its_commit_upstream_is_not_counted():
    cases = [
        [],                                                          # nothing of CH's landed
        [_commit("rbmp: something else")],                           # a different fix
        [_commit("Revert \"rbmp: decode 1-bit paletted BMPs\"")],    # a revert isn't the fix
        [_commit("rbmp: decode 1-bit paletted BMPs (#20301)")],      # landed through another, merged pull request
    ]
    for commits in cases:
        get, _, _ = _fake_github([_pr("libretro/RetroArch", 20279, "rbmp: decode 1-bit paletted BMPs")],
                                 {"libretro/RetroArch": commits})
        assert refresh.landed_by_commit(get) == [], commits
    # the same title with its own number, other case and spacing still counts
    get, _, _ = _fake_github([_pr("o/r", 7, "Fix the  Thing")], {"o/r": [_commit("fix the thing (#7)")]})
    assert len(refresh.landed_by_commit(get)) == 1


def test_one_unreadable_project_or_an_awesome_list_never_sinks_the_count():
    get, calls, err = _fake_github(
        [_pr("a/blocked", 1, "t"), _pr("b/awesome-x", 2, "t"), _pr("c/ok", 3, "t")],
        {"a/blocked": OSError("HTTP Error 403: Forbidden"), "c/ok": [_commit("t")]})
    rows = refresh.landed_by_commit(get)
    assert [r["repo"] for r in rows] == ["c/ok"]
    assert not any("awesome" in u for u in calls[1:])  # lists aren't fixes, same as the merged search
