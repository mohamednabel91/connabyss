### I build small languages and tools that do things they shouldn't.

<!-- auto:merged-line -->
**56 PRs merged into 30 other projects**: [LightRAG](https://github.com/HKUDS/LightRAG/pull/4664) · [claude-seo](https://github.com/AgriciDaniel/claude-seo/pull/392) · [text-to-cad](https://github.com/earthtojake/text-to-cad/pull/708) · [plannotator](https://github.com/backnotprop/plannotator/pull/4988) · [pr-agent](https://github.com/The-PR-Agent/pr-agent/pull/5174) · [RetroArch](https://github.com/libretro/RetroArch/commit/43aca216c73b4fccffed7c2f7345a6906678dc1e) · [and 24 more](CONTRIBUTIONS.md)  
**Credited in the OEIS** (the number-sequence encyclopedia): [A343507](https://oeis.org/A343507) · [A398813](https://oeis.org/A398813) · [A402223](https://oeis.org/A402223) (my own)
<!-- /auto:merged-line -->

Finish an infinite loop, find new OEIS terms, check whether your AI really fixed it. Tap a card to try it.

<!-- auto:cards-img -->
<a href="https://connabyss.github.io/past-forever/"><picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/connabyss/connabyss/wall/blank.png"><img src="https://raw.githubusercontent.com/connabyss/connabyss/wall/card-pf.png?v=23" width="33%" alt="Past Forever: start at x = 5, forever x = x × x gives …918212890625, and show x × x = x says yes (proved). 4,311 random loops checked against plain arithmetic, 0 wrong. Unbroken 23 days. Try to break it in your browser."></picture></a><a href="https://connabyss.github.io/trawl/"><picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/connabyss/connabyss/wall/blank.png"><img src="https://raw.githubusercontent.com/connabyss/connabyss/wall/card-trawl.png?v=23" width="33%" alt="Trawl: three new terms of OEIS A343507, a(10) = 19295451536, a(11) = 91328826321, a(12) = 1490709825264. Run a hunt in your browser."></picture></a><a href="https://github.com/connabyss/bite"><picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/connabyss/connabyss/wall/blank.png"><img src="https://raw.githubusercontent.com/connabyss/connabyss/wall/card-bite.png?v=23" width="33%" alt="Bite: did your fix really fix it? Two fixes from bite --demo, each taken back out: the tests fail without the no-negative-prices fix, and no test fails without the no-0.30000000000000004 fix. pip install bite-check."></picture></a><a href="https://connabyss.github.io/past-forever/"><picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/connabyss/connabyss/wall/card-pf.png?v=23"><img src="https://raw.githubusercontent.com/connabyss/connabyss/wall/blank.png" width="100%" alt=""></picture></a><a href="https://connabyss.github.io/trawl/"><picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/connabyss/connabyss/wall/card-trawl.png?v=23"><img src="https://raw.githubusercontent.com/connabyss/connabyss/wall/blank.png" width="100%" alt=""></picture></a><a href="https://github.com/connabyss/bite"><picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/connabyss/connabyss/wall/card-bite.png?v=23"><img src="https://raw.githubusercontent.com/connabyss/connabyss/wall/blank.png" width="100%" alt=""></picture></a>
<!-- /auto:cards-img -->

**How they work, and how sure they are**

- **[Past Forever](https://github.com/connabyss/past-forever)** proves where a loop's last digits freeze, using hand-written rules, and says `can't see the end` when no rule applies. Thousands of random loops are checked against plain arithmetic; no mathematician has reviewed the rules yet. [Every rule](https://github.com/connabyss/past-forever/blob/main/HOW_IT_KNOWS.md) · [Try to break it](https://github.com/connabyss/past-forever/blob/main/BREAK_IT.md)
- **[Trawl](https://github.com/connabyss/trawl)**'s searches found three new terms of [OEIS A343507](https://oeis.org/A343507), from Erdős problem 727, each checked again with separate code. [The story](https://github.com/connabyss/trawl#where-it-came-from-erdős-problem-727)
- **[Bite](https://github.com/connabyss/bite)** takes each fix back out of your code and reruns the tests. If they still pass, nothing guards that fix. Free, no key. [What it found in public repos](https://github.com/connabyss/bite/blob/main/docs/track-record.md)

---

<!-- auto:shift-head -->
#### Behind it: one person and [58 robots](https://connabyss.github.io/room/). [$0 in robot wages](CREW.md).
<!-- /auto:shift-head -->

<!-- auto:shift-img -->
<sub>Small automated programs test, review and publish these projects around the clock. Here is what they did in the last 24 hours, as of 09:42 UTC. Tap a number to check it.</sub>

<a href="https://connabyss.github.io/room/"><picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/connabyss/connabyss/wall/blank.png"><img src="https://raw.githubusercontent.com/connabyss/connabyss/wall/shift-runs.png?v=2026-12-14T09" width="25%" alt="2,309 robot runs in the last 24 hours, 7 failed. Opens the Machine Room."></picture></a><a href="https://github.com/search?type=pullrequests&q=is%3Apr%20is%3Amerged%20is%3Apublic%20user%3Aconnabyss%20merged%3A2026-12-13T09%3A42%3A50Z..2026-12-14T09%3A42%3A50Z"><picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/connabyss/connabyss/wall/blank.png"><img src="https://raw.githubusercontent.com/connabyss/connabyss/wall/shift-merged.png?v=2026-12-14T09" width="25%" alt="53 pull requests merged on my public repos in the last 24 hours, 1 merged by a robot. Opens the list."></picture></a><a href="https://github.com/connabyss/past-forever/blob/main/siege/README.md"><picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/connabyss/connabyss/wall/blank.png"><img src="https://raw.githubusercontent.com/connabyss/connabyss/wall/shift-siege.png?v=2026-12-14T09" width="25%" alt="13 tries to break Past Forever (make it give a wrong answer) in the last 24 hours, 1 being checked for a wrong answer. Opens the break-it game."></picture></a><a href="https://github.com/connabyss/trawl/issues/127"><picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/connabyss/connabyss/wall/blank.png"><img src="https://raw.githubusercontent.com/connabyss/connabyss/wall/shift-hunt.png?v=2026-12-14T09" width="25%" alt="The hunt for the 13th term of OEIS A343507 has cleared every number up to 38,530,709,825,264. Opens its live status."></picture></a><a href="https://connabyss.github.io/room/"><picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/connabyss/connabyss/wall/shift-runs-phone.png?v=2026-12-14T09"><img src="https://raw.githubusercontent.com/connabyss/connabyss/wall/blank.png" width="50%" alt=""></picture></a><a href="https://github.com/search?type=pullrequests&q=is%3Apr%20is%3Amerged%20is%3Apublic%20user%3Aconnabyss%20merged%3A2026-12-13T09%3A42%3A50Z..2026-12-14T09%3A42%3A50Z"><picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/connabyss/connabyss/wall/shift-merged-phone.png?v=2026-12-14T09"><img src="https://raw.githubusercontent.com/connabyss/connabyss/wall/blank.png" width="50%" alt=""></picture></a><a href="https://github.com/connabyss/past-forever/blob/main/siege/README.md"><picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/connabyss/connabyss/wall/shift-siege-phone.png?v=2026-12-14T09"><img src="https://raw.githubusercontent.com/connabyss/connabyss/wall/blank.png" width="50%" alt=""></picture></a><a href="https://github.com/connabyss/trawl/issues/127"><picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/connabyss/connabyss/wall/shift-hunt-phone.png?v=2026-12-14T09"><img src="https://raw.githubusercontent.com/connabyss/connabyss/wall/blank.png" width="50%" alt=""></picture></a>
<!-- /auto:shift-img -->

<!-- auto:art-img -->
<a href="https://connabyss.github.io/room/"><picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/connabyss/connabyss/art/pen-phone.png?v=2026-12-14T09"><img src="https://raw.githubusercontent.com/connabyss/connabyss/art/pen.png?v=2026-12-14T09" width="100%" alt="A chart of my robots' last 24 hours, one row per project: the line shows how many automated runs started, pink dots are failures and gold diamonds are pull requests other people got merged. Opens the Machine Room, where each run links to its log."></picture></a>
<p><sub>The same 24 hours as a chart, one row per project: the line is work started, pink dots are failures, gold diamonds are other people's pull requests merged. <a href="https://connabyss.github.io/room/">Every run, with its log →</a></sub></p>
<!-- /auto:art-img -->

<!--
*1 he says "I". the build log says otherwise.
   word 1 of 12: he
   next: he never reads response headers. i live in them.
         curl -I https://above-your-pay-grade.connabyss.workers.dev
-->

<!-- auto:sponsors -->

<!-- /auto:sponsors -->
