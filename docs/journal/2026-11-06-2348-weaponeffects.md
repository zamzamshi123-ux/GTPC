# 2026-11-06: CWeaponEffects from source, but for Render

**Done**: all of CWeaponEffects but Render (#332), straight from Android's source, and CWeaponInfo's implicit constructor. `gCrossHair` stays declared, as it has a constructor.

**Learned**: `CWeaponInfo_dtor` is a declared inline destructor in the original, and declaring it fails the link: see the symptom file.

**Next**: Render (3888 bytes) needs CCamera's layout (m_WideScreenOn, ActiveCam, Cams[]), CSprite and a CPed::GetWeaponSkill declaration, none of which are in the headers yet. `CWeaponInfo_dtor` stays in asm.
