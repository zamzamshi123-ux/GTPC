# 2026-11-13: near-miss pass on the closest drafts, and a screen of unused-local counts (tiny7)

**Done:** started from nearmiss/abs-gaps2.txt (#2095).

- 535fa0 `CEntity::PreRender` MATCHES. Bracketing the flare's Max arithmetic argument (#2044's form) schedules the
  corona's `push 1` as the original does (17 -> 7 bytes). Four unused locals (FAKEMATCH #2099) fix the tree distance's
  x-product factor order. Any 4 or 7 work.
- 6f7900 `CTrain::DoTrainGenerationAndRemoval` MATCHES with 22 unused locals (FAKEMATCH #2101). Any count from 20 to 24
  works. It's the count family na9 found (docs/symptoms/2026-11-12-1609). Earlier probe sweeps stopped below 20.
- 5e2530 `CPed::ProcessEntityCollision` 48 -> 41 bytes, all stack slots now. The xor cl/dl swap needed the flags'
  declaration order and their `&&` order changed together (symptom 0111). vecLandSpeed declared and then assigned
  fixes the 2D magnitude's order.
- 4b3fc0 `CEventDamage::ComputeDamageAnim`: bShotgun as one initialiser fixes the zero store's position (symptom
  0111). One merged `m_nAnimId = ANIM_STD_NUM` block is left: cl keeps the second copy and the original keeps the first.
- 687530 `PlayerControlFighter`: unchanged at 6 bytes. The break-fight difference's components are squared z, y, x in
  the original and x, z, y here. Counts, DotProduct, temporaries and GetMatrix forms didn't change it.
- Leads noted in the drafts' comments, not applied, because no natural form was found:
  - 575130 `PrintMap` goes from 881 bytes to 9 (stack slots only) with 9 or 10 unused locals.
  - 6c94a0 `CPlane::PreRender` goes from 17 normalised instructions to 7 with 8 or 16 unused locals.
  - 4a2c40 `FxEmitterBP_c::Render` goes from 19 to 13 with 2 or more unused locals.

**Learned:**

- A whole-function screen is cheap: 0 to 47 unused `int nUnusedN = 0;` locals at the top, one gp3b batch per draft
  (`/home/owner/.cache/gtasa-pc/helpers/tiny7/screen.py`, list format `addr unit sym`). It covered 85 eligible drafts (abs-gaps2 order, skipping held
  units) in about 40 minutes.
  - Results: 6f7900 matches, PrintMap goes from 881 to 9 bytes, and 9 others moved partway. Nothing else moved.
    535fa0's count was found by gen.py's probe generator, not by the screen.
  - Windows can be narrow and high: 20-24 for 6f7900, 4 or 7 for 535fa0, 9-10 for 575130.
  - Earlier "1-8 valued locals" probes miss most of these windows.
- A batch score that only differs in stack offsets doesn't move with statement generators or with dead locals added in
  the block (PrintMap's legend locals).

**Next:** the remaining ~150 drafts (larger gaps) haven't been screened. For PrintMap, 6c94a0 and 4a2c40, look for the
locals the original really had. These are PC-only functions or blocks that were written from the asm.
