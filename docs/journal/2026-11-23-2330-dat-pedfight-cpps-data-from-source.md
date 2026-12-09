# 2026-11-23: dat, PedFight.cpp's .data from source: the five unread floats and the anim id table around gArse1 (#3736)

**Done:** PedFight.cpp defines `gaUnusedFightFloats[5]` (1.2, 0.95, 1.4, 2.0, 2.7) ahead of Android's gArse1,
gOldArse and gArse2, and `gaUnusedFightAnims[2][17]` after them (ANIM_MELEE_ATTACK_1 to ANIM_WEAPON_THROW_HI, and
ANIM_STD_MELEE_FWD to ANIM_STD_WEAPON_CROUCH_RIGHT without ANIM_STD_DETONATE and ANIM_STD_WEAPON_2IDLE). cl emits
the file's `.data` as the original's 0xa8 bytes at 8d21f8, and asm/data/008d21f8_aSs_33s_33.asm and 008d2218.asm go.
config/data's row is now one block from 8d21f8. Both names are invented (the naming rule's comment says so): nothing
reads either, and neither Android nor libGTASA has them. No byte of the build changes.

**Evidence:** LINK lays out an object's `.data` in one run. The original has these between Ped.cpp's last `.data`
(8d21f0) and PedGeometryAnalyser.cpp's (8d22b0), around PedFight.cpp's gArse1 (8d220c) and ahead of its
KillPedWithCar statics (8d22a0), so they're PedFight.cpp's (docs/data-left.md had PedAttractor.cpp and PedComments.cpp
as candidates for the floats: neither can put data between PedFight.cpp's). The run starts 8-aligned, with 4 zero
bytes after Ped.cpp's, and cl aligns a global array to 8 (and the section with it), so the floats are an array. The
two anim id rows are one array: two `int32[17]` would put 4 bytes of padding ahead of the second, which is at
8d225c, right after the first.

`link7.py --emulate-order --compare`, section_drift (origin/main d2eb199e5 / after):
- .data: 73.12%, from 8d21f8 / 98.16%, from 8e26e4 (RenderWare's cpuext.c, 0xc late: its own pull request);
- .rdata: 15.35% from 85a32c either way.

Before, asm/'s two objects came after Ped.cpp's run and after PedFight.cpp's (they have no code, so they're ranked by
the data ahead of them), and every `.data` input after 8d21f8 was 4 to 0x10 bytes early or late: PedType.cpp's,
d3d9vertexshaderutils.c's and D3DX's d3dxvec3.obj's were alignment-phase shifts of that.

**Learned:** cl 13 aligns a global array to 8, so `int a[17]; int b[17];` has 4 bytes between them, and a section
holding an array is 8-aligned ([symptom](../symptoms/2026-11-23-2330-cl-aligns-a-global-array-to-8-so-two-arrays-back-to-back-have-padding-between-them.md)).

**Gates:** all passed (build.py `matches`, original 23343eaae1b8ec10, patched equal, try-func --all 0 failed, --nonmatching --link-only built, check-relocation 0 unexplained, link7.py --nonmatching --check exit 0, gen-ide.py --check, check-build-tools.py 0 problems).
