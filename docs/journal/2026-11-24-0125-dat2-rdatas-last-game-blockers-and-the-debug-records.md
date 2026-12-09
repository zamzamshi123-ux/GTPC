# 2026-11-24: dat2, .rdata's last three game files from source, and asm/'s 858380 and 88df44 are a /DEBUG link's records (#3736)

**Job:** the three asm/ files of `.rdata` that LINK 7.0 put after their object's run (docs/data-left.md), each from
its object's source at its place, then the 0x6c zeros at 88df44. Under the maintainer's rule of 2026-11-23 (right
bytes and readable code are enough), each form is tagged under #4010 with what it stands in for.

**Done:**
- *script9.cpp's COLMISSION pair (85a32c).* Under the precompiled header cl emits a unit's copies of header
  `static const` aggregates in the reverse of their first reads. AddScriptCheckpoint's tube case now reads
  COLMISSIONTORUS's red, green and blue (the same 255, 0, 0) and COLMISSIONTUBE's alpha, and the torus case reads
  COLMISSIONTORUS's as Android's does. That gives the tube's copy first, as the original has it, and 4935a0 keeps its
  bytes. Reading only the tube's alpha keeps the torus first: what counts is the first read of each.
- *Camera.cpp's movie-tool strings (862f98).* There are 26 `extern const char gszMovieTool...[]` at the end of the
  file, in the original's order (the table's last name first). cl puts them at the end of Camera.cpp's own `.rdata`
  constants, at the original's offset 0x94, and every array is padded to 4 as the literals were. The functions above
  them, the count-fragile ones included, lose no symbols. The three `.data` tables in asm/data point at the arrays by
  their names. They stay in asm/ because their header is still unknown. A table defined at the top, where its `.data`
  would come out first, costs about 28 symbols ahead of the fragile Camera functions, whose joint room is -6..+6. One
  struct of the strings doesn't work: cl aligns any object of 64 bytes or more to 8, and that put it at 0x98.
- *TaskAttack.cpp's 0.0225 (86d9c0).* `static const float minSpeedSqr = 0.15f * 0.15f` in
  CTaskComplexDestroyCarMelee::MakeAbortable is a COMDAT of its own. A config/data row places it between the two
  vtables, and TaskAttack.csv's `__real@3cb851ec` alias is gone. That function was the alias's only reader.
- *88df44 and 858380 are the linker's /DEBUG records, both zeroed.* LINK 7.0 with `/DEBUG` needs MSOBJ10.DLL, which
  deps/vc7/BIN lacks. A scratch toolchain was made with the DLL from en_vs.net_pro_full.exe's COMMON7/IDE. With it,
  LINK puts the debug directory (0x1c bytes) at 858380, the first thing in the `.rdata` group, and the CodeView record
  in `.rdata$debug`, between the `.rdata` group and `.rdata$r`. In the original those are 858380's 0x1c zeros and
  88df44's 0x6c. The cracked exe's debug directory (moved to .HOODLUM) gives a CodeView record of 0x69 bytes, which
  is RSDS, the GUID, the age and an 80-character PDB path. Padded to 4, that is 0x6c. link7.py now gives LINK 88df44's
  asm/ object as a `.rdata$debug` section, so it lands there and not ahead of RenderWare's `.rdata`. ld's build is
  unchanged. A real `/DEBUG` link would need MSOBJ10.DLL in deps/vc7 and a PDB path of exactly 80 characters, and
  postlink.py would have to zero both records. That stays a question for the maintainer.

`link7.py --emulate-order --compare`, section_drift (origin/main 46fdeca91 / with the three / with link7.py's
`.rdata$debug` too):
- .rdata: 30.04%, from 85a32c / 40.22%, from 874c18 (RenderWare's first `.rdata`, 0x6c late from 88df44's object) /
  65.20%, from 88766c (Uuid.lib's cguid_i.obj, which #4007 drops); rebased on 16d402297 (with #4007): 97.08%, from
  88e498 (TaskCar.cpp's EH table);
- .data 100% and .text 9.23% (first drift 460630) in the first three.

**Left:** the movie tool's three `.data` tables (header unknown). In `.rdata`, everything up to the EH tables
(`.xdata$x`, from 88e498) is in place, and those follow the function order (#3750).

**Learned:** cl 13 aligns a global object of 64 bytes or more to 8, a struct of chars included, and smaller ones to 4
([symptom](../symptoms/2026-11-24-0125-cl-aligns-an-object-of-64-bytes-or-more-to-8-and-link-70s-debug-records-are-in-rdata.md)).
LINK 7.0's debug directory comes first in `.rdata` and its CodeView record in `.rdata$debug` (same symptom).

**Gates:** all passed after the rebase on 16d402297 (build.py `matches`, original 23343eaae1b8ec10, patched equal, try-func --all 0 failed, --nonmatching --link-only built, check-relocation 0 unexplained, link7.py --nonmatching --check exit 0, gen-ide.py --check, check-build-tools.py 0 problems).
