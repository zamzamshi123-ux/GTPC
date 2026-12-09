# 2026-11-26: (iss) review of every open issue and of project #4

**Asked:** the maintainer wanted every open issue and the GitHub project board ("Grand Theft Auto - San Andreas
Compact EXE", user project #4) reviewed and tidied. That meant closing what's done or duplicated, updating stale bodies,
and fixing labels, milestones, board Status and Priority. Issues and the board only: nothing in src/, tools/ or config/
changes.

**Answer:** 30 issues were open before the review and 30 are open after it. None was done or a duplicate:

- Each of the 22 open FAKEMATCH issues still has at least one `FAKEMATCH (#N)` tag on origin/main 256821e04.
- The tracking issues (#3736, #3750, #3739, #3740, #3741, #2746) each have an item left.
- #3296 and #3403 still hold questions for the maintainer.

The review updated 30 bodies, added labels to one issue, moved one to another milestone and changed 8 board Statuses.
It found one inconsistency: **#2781 is closed, but its three tags are still in replay.cpp** (2119, 2349, 2369). The
maintainer closed it on 2026-11-25 at 18:55Z with no comment. It is left for the maintainer, not reopened.

## Method

- Listed the open issues with their bodies and comments (`gh issue list --state open --json ...`). Listed the board
  with `gh project item-list 4`.
- Collected every `FAKEMATCH (#N)` on origin/main with `git grep -n 'FAKEMATCH (#' origin/main -- src` and counted
  the lines per issue:
  - Every open FAKEMATCH issue has 1 to 3 lines.
  - Three closed issues are also named in the grep. #2659 and #2730 appear only in history comments ("was FAKEMATCH
    #2659", "(FAKEMATCH #2730)"). #2781's three are live tags.
- Read each issue's latest comment for live claims, and checked the open PRs (#4180 and #4181, both zsrv's #3750
  work; #4180 merged during the review).
- Compared the tag sites in each FAKEMATCH body's top section with the grep. Every body's line numbers had drifted
  (#2104's tag is now at carctrl.cpp:4414, not 1721). Some bodies list more sites than there are tag lines, because one
  tag comment covers a block.

## What changed

**Bodies (30):**

- **The 22 FAKEMATCH issues** (#2101, #2104, #2167, #2291, #2303, #2462, #2672, #2686, #2721, #2726, #2735, #2739,
  #2740, #2748, #2820, #2864, #2881, #2892, #2970, #3024, #3039, #4010): each gets a status line at the top. It gives
  the tag lines on origin/main 256821e04, says that the line numbers further down are older, and links the latest
  comment. The old text stays unchanged below it. None had a checklist to tick.
- **#3750:** a status line after the intro: 47 of 11735 out of place in 31 objects after #4179 (ccs) and #4177 (rad).
  rad's status line said "#4177 open"; it now says merged.
- **#3736:** a status line saying that function order (#3750) is the only item left, and that `LINK7_BY_DEFAULT` is
  still False.
- **#3739, #3740:** status lines saying that #4118 (ide2) is merged, and that what's left follows the
  `LINK7_BY_DEFAULT` switch.
- **#3741:** a status line saying that #3934 (modern.py) was the first step and a linker path is left.
- **#2746:** a status line listing the asm data left (4 `.data`, 7 `.rdata` and 2 `.bss` files; docs/data-left.md),
  and what items 3 and 4 wait on.
- **#3403:** a status line saying that only ChooseDJBanterIndex's `== true` is unsettled, and that zsrv's rounds use
  this issue as their claim umbrella.
- **#3296:** a status line saying that every decision in the 2026-11-18 summary is answered. It lists which of round
  4's six questions are still open: 2, 3, 5 and 6. Questions 1 and 4 were settled by #4178 and #4177. The old body is
  kept in a `<details>` block.

**Labels:** #3403 had none, and now has `ai` and `cleanup`. Every other open issue already had `ai`, and the
FAKEMATCH and cleanup ones had `cleanup`.

**Milestones:** #2746 (moving data to source) went from Phase 1 to Phase 2, as data work belongs there. Every other
open issue already had the right milestone.

**Board Status:**

| issue | from | to | why |
|-|-|-|-|
| #2864, #3039 | Backlog | In progress | zsrv's `v6d` claimed both at 08:39Z |
| #2101, #2104 | In progress | Backlog | `ld4` released both at 04:25Z |
| #3739, #3740 | In progress | Backlog | ide2 released both; what's left waits on #3736's switch |
| #3741 | In progress | Backlog | mod released it on 2026-11-23; optional |
| #2746 | In progress | Backlog | no claim since 2026-11-23 |

board-sync.sh added nothing and marked nothing Done: every open issue was already on the board, and every closed one
was already Done.

## Board after the review

133 items: 103 Done, 25 Backlog and 5 In progress (#2864, #3039, #3403, #3736, #3750). Every item has a Status and a
Priority. #3736 is P0, #3750 and #2746 are P1, and the rest are P2.

## For the maintainer

- **#2781:** closed on 2026-11-25 at 18:55Z, but replay.cpp still has three `FAKEMATCH (#2781)` tags (2119, 2349,
  2369). Either reopen it, or say that the tags are accepted so they can be turned into notes. This is also round 4's
  question 6 on #3296.
- **#3296's** round-4 questions 2, 3, 5 and 6 are still waiting.
- **#3403:** only one undetermined, untagged item is left (ChooseDJBanterIndex 4ea2d0). It could close once the
  rounds stop using it as their umbrella.
- **#3750's priority:** it's P1, but it's the only thing left on the P0 #3736.
