# 2026-12-04: peds sprayed or gassed say their PAIN_SPRAYED line (GTA_FIXES, from SilentPatch, spG, #5007)

**Done.** SilentPatch's "A unique pain sound is now used by peds sprayed with a spray can, fire extinguisher, or choking
on a tear gas" (SilentPatch for GTA SA, MIT, by Silent, used with his permission), rewritten as plain source under
`GTA_FIXES` in `CPedDamageResponseCalculator::ComputeWillKillPed` (Events.cpp).

**Cause, in our source.** `CONTEXT_GLOBAL_PAIN_SPRAYED` has a row in `gSpeechContextLookup` with sounds for the
pedestrians', cops', gangs' and girlfriends' voices (348: 21, 21, -1, 21, 21), but nothing in the game says it: the
only `Say`s of pain in `ComputeWillKillPed` are `PAIN_CJ_DROWNING`, `PAIN_LOW` and `PAIN_HIGH`, so a ped hit by the
spray can, the extinguisher or tear gas gave the usual low or high pain line. SilentPatch jumps in at `4B3349` (1.0
US), the pain-audio branch's test after the drowning case, and says `PAIN_SPRAYED` there for those three weapons
unless the inflictor's gun task is pistol-whipping (a hit with the can, not a spray).

**The change.** Under `#if defined(GTA_FIXES)`, one more case between the drowning one and the low/high pain choice:
for `WEAPONTYPE_TEARGAS`, `WEAPONTYPE_SPRAYCAN` and `WEAPONTYPE_EXTINGUISHER`, unless the inflictor is a ped whose
`CTaskSimpleUseGun`'s command is `GCOMMAND_PISTOLWHIP`, the victim says `PAIN_SPRAYED` (and not `PAIN_LOW`/`PAIN_HIGH`).
Without `GTA_FIXES` the code is as before.

**Next.** #5007's list: CJ's shooting lines on mouse and keyboard, the passengers' comments on running peds over.
