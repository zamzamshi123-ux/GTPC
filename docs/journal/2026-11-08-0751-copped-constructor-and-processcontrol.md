# 2026-11-08: CCopPed's constructor and ProcessControl

**Done**: the two functions #231 left in asm both match, so CopPed.cpp has no asm left. To get there, `CPed` declares
`m_nShootRate` (0x719) and `m_nAttackTimer` (0x74c), `CPedIntelligence` has `GetPedDecisionMakerType`, and `eCopType`
lists all eight types (Android's names).

**Learned**: the constructor's switch shares code between cases: NORMAL, MOTORCYCLE, RURAL and the default all end in
one block (only the model pushed before it differs), and SWAT/HELI_SWAT share a case. Written as Android writes it, with a
case each, cl gives the same code. The one change from Android is the order at the end: the original clears `m_pPartner`
before the five criminals, not after. ProcessControl matched as Android has it, with the `bRemove` local.

**Next**: nothing left in #231.
