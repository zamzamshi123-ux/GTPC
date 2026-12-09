# 2026-11-15: which loops cl 13 rotates, and FillBuffer (rotate)

**Done:** 5027d0 `CAEWMADecoder::FillBuffer` MATCHES (395 bytes off to 0). Patched the worktree's logging C2 to report
`loop_rotate`'s exit and the header's and latch's tuples, then tried loop forms on small cases and on FillBuffer. Every
natural spelling of a `total < size` loop is rotated (list in docs/symptoms/2026-11-15-0431-*); with rotation switched
off the plain `while` gives the original's code exactly, so only the test's place differed. The form that matches tests
`hr` first: `HRESULT hr = S_OK; while (SUCCEEDED(hr) && total < size)`. cl rotates that `hr` test and global
optimisation threads both copies away, which leaves `total < size` as one test at the top. The source now has the body
under `if (SUCCEEDED(hr) && m_wAudioStreamNum == wStreamNum)`; `if (FAILED(hr)) break;` or `continue;`, or a do-while on
`SUCCEEDED(hr)`, give the same bytes. The WMA decoder has no Android counterpart, so there are no rows or columns to
check it against.

Swept the game drafts (78 rows) for loop-shape differences: backward conditional jumps and backward `jmp`s in ours
against the original's disassembly. Nothing else has a guard and a bottom test where the original has one top test, or
the reverse. The differences that showed up are layout: 455000 `CPickups::RenderPickUpText` lays the arms out after the
loop body and jumps back into it; 45d760 `CReplay::ProcessLookAroundCam` lays a clamp's arm out later and jumps back
from it; 5664a0 has two short list-walk loops in ours that the original doesn't have; 457410 `CPickup::Update` has a
loop through 457bde that our draft doesn't have yet. The rest were counting noise: a listing cut where one side ends,
`loop` instructions decoded from jump tables.

**Learned:** rotation copies the header block only, so in `a && b` only `a` is rotated. When `a` can be seen through
after the loop pass, its copies go away and `b` is left as an unrotated test. cl doesn't rotate do-while loops, loops
on `a || b` or loops inside `try`. An inline `__asm` or intrinsic 222 in the header also stops it.

**Next:** none for rotation. For a draft whose loop test is at the top in the original and duplicated in ours, look
for a status variable tested first in the condition.

Tools: .wt/rotate/build/lay/rot.py (the loop_rotate logging patch, used with ida/layout/kit/lc.sh),
build/rot/{vr.py,gen.py,sweep.py,origstat.py,loops.py}; notes in ~/.cache/gtasa-pc/ida/rotate/NOTES.md.
