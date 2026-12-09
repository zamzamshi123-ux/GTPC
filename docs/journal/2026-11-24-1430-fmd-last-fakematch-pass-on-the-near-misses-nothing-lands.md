# 2026-11-24: the last FAKEMATCH pass, on the measured near misses: nothing lands (fmd)

**Done.** The maintainer asked for one more FAKEMATCH pass, on the measured near misses only, and then a stop. No tag
was removed: each near miss is blocked by something I could measure. Each issue has a comment with what I tried. Each
open FAKEMATCH issue's body now starts with a status line: the tags are known compiler-steering debt as of this pass. I
didn't edit #2892 (gtr's) or #3296 (the decisions summary). One comment-only change goes in this PR: occlusion.cpp
still had `FAKEMATCH (#2244)` on the three-arm corner test. The maintainer accepted that site as readable in #4044 and
the issue is closed, but #4044 didn't change this line. The line now reads "Accepted as readable", with the same number
of lines.

- **#2668** (_rpD3D9VertexDeclarationInstWeights 752320).
  - **The four numbers.** I read the `[tv<n>]` numbers mod 4 off VC6's `commute` lines for D3DCOLOR's dst+1 and dst[0]
    reads and UBYTE4N's dst[2] and dst[1] reads. fmc's two-statement D3DCOLOR form gives (1, 0, 3, 1). The SDK object
    needs (1, 0, x, 0), with x not 0.
  - **Statement shapes.** I crossed 225 statement shapes of the two remainders. Every one is (1, 0, 3, 1) + k or
    (1, 0, 3, 3) + k, so UBYTE4N's dst[1] is always an even step from D3DCOLOR's dst+1, and the target is an odd one.
  - **Other changes.** About 90 more (casts, compares, constants, named locals in the cases between the two sites)
    change nothing, or move all four numbers by the same amount.
  - **The one odd step.** With D3DCOLOR's conversions in named locals, UBYTE4N comes out in the SDK object's order. But
    then D3DCOLOR's remainder reads its bytes from the locals, where the object loads them from dst.
  - Symptom: [2026-11-24-1430 (parity)](../symptoms/2026-11-24-1430-vc6-statement-shapes-move-a-functions-address-temporaries-together-so-their-parity-holds.md).
- **#2547** (_rwD3D9DecompressDXT1 81e720). The flag form is still 10 lines off.
  - **Labels.** The SDK object's `$L` labels match ours whether the helper is written out or not, so they are no
    evidence either way.
  - **The col_2/col_3 swap** is a priority tie decided by first reference. The helper's call refers to its arguments
    right to left, so col_3 comes first. Written out, col_2 does.
  - **Reorders.** Making col_3 come first by reordering the arms or the interpolations is 122 or 141 lines off.
  - Symptom: [2026-11-24-1430 (right to left)](../symptoms/2026-11-24-1430-vc6-an-inlined-call-refers-to-its-pointer-arguments-right-to-left.md).
    I didn't re-try d3d9convrt.c's helper: written out, its early return from a nested loop needs a goto or a flag.
- **#2291** (bacamera.c).
  - **The SDK macros.** rwplcore.h's `RwV3dScale` and `RwV3dIncrementScaled`, used as they are, are 9 and 14 lines
    off (CameraBuildParallelViewMatrix, CameraSync).
  - **The scale in brackets** (`(scale)`) is the same 9 and 14: VC6 folds nested brackets into one paren node.
  - **Scale and add.** RwV3dScale into a temporary vector plus RwV3dAdd is 56 and 131 lines off.
  - **Other headers.** rtquat.h and rtslerp.h only use the same two macros.
- **Other near misses** in the issue comments (#2302, #2356, #2726, #2735, #2739, #2748, #2781, #3489): most have live
  claims by zsrv's agents (pd3, msc, rwv, c2t, inl2). The rest have had this morning's passes (fmb, fmc, cpy5). I read
  #2748's (a dead read that numbers CamPos's members), but the forms its notes and fmc's journal list cover the spellings
  I'd have tried.

**Kit.** ~/.cache/gtasa-maintainer/fmd/ has the VC6 logging harness (lg6.sh, lgv.py), the four-number reader
(vec.py, rel.py), the generators (g1 to g6, g81) and labels.py, which lists an object's `$L` labels against an SDK
member's.
