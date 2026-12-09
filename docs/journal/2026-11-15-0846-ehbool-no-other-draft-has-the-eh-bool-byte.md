# 2026-11-15: ehbool, no other game draft has #2600's EH bool byte

**Done:** looked for more cases of #2600's rule
([symptom](../symptoms/2026-11-15-0704-an-inlines-bool-argument-in-an-eh-function-is-a-byte-range-that-takes-al.md)). In a
function with EH, an inline's `bool` parameter given an argument that reads memory keeps a `$T`, which takes al where the
original takes the next register round.
- **Screen:** of the 75 game drafts on 80594bae5, 17 have an `fs:` access in the original's code, and 4d47f0 has matched
  since #2600. Each of the 17 ran through `try-func --flags /DNONMATCHING --diff`, one at a time. A difflib alignment of
  the two listings, with addresses and relocated displacements masked, was then searched for two things: hunks where only
  registers differ, and pairs of the same instruction with different byte registers.
- **Byte registers:** only two drafts have a byte register differing:
  - 45f380 `CReplay::PlayBackThisFrameInterpolation`: `unk_97f66d = pPacket[1] != 0;` is `setne al` in ours and
    `setne dl` in the original. It's a plain store to a global, with no inline and no bool parameter. The ternary, the
    `(bool)` cast and an if/else of true and false all give the same al. The code just before it isn't the original's
    (the camera packet's matrix copy and its x87 come in another order), so the rotation leading in already differs. The
    draft is 2550 bytes off.
  - 63e990 `CTaskComplexEnterCar::CreateNextSubTask`: `sete cl` against `sete dl`. This is the rotation that has been
    known since 0x261 (the AfterSimpleCarAlign vtable load), and there's no bool inline in front of it.
- **Register-only hunks:** none of the other register-only hunks is a byte temporary at a bool setter:
  - 6513a0 and 710310: ebx/ebp colouring swaps;
  - 606ba0: esi/edi;
  - 68dc60: a member pointer reloaded into eax for ecx, inside an `||` chain after a layout difference;
  - 46b460 and 604500: argument loads one turn apart, after code that already differs;
  - 4dd4a0 and 5f8900: one `xor` or `cmp` each.
  The drafts' bodies call bool parameters with constants only (`AddEvent(event, false)`, `GiveWeapon(..., true)`), and
  constants make no `$T`.
- **FAKEMATCH tags:** the tags inside EH functions (52 tag lines, mapped to their functions by name) contain no odd bool
  cast, no setter if/else and no bool local that works round this effect:
  - #1691's bool local is an inline-weight workaround;
  - #2103's if/else replaces a re-tested `GetRandomTrueFalse()` and appears without EH too (ChoosePoliceCarModel);
  - #2269's FireSniper flag is a reader removed after allocation (fmE's reading);
  - #2244 isn't an EH function.

**Learned:** #2600's lever was used up by 4d47f0. No other draft has a `$T` byte at a bool setter.

**Next:** nothing on this lever. The tools are in `~/.cache/gtasa-pc/helpers/ehbool/`. `fs.py <rows>` screens rows for
`fs:`, needs devenv.env's python and reads `build/gta_sa_original.exe`. `run.sh` runs the serial diffs. `al.py <diff>
[1]` gives aligned hunks (REG only with `1`). `byte.py <diff>` finds byte-register pairs. `fm.py` maps FAKEMATCH tags to
EH functions. `eh-all.txt` lists the 1739 game rows with EH.
