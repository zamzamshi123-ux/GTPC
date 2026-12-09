# CPad's constructor

**Done:** #38's `CPad::CPad` (`541d80`): `Clear(true, true)`, from this binary, as Android's source declares it with no
body. Defining it didn't change `Pads`' initialiser or anything else in Pad.cpp.

**Next:** `CPad::Initialise` (`541d90`) clears both pads and zeroes `Mode` (0x10a) rather than Android's
`currentPadId = C`, but it needs `m_bDebugCamPCOn` declared in Pad.h, which every file including Pad.h would count;
`ResetAverageWeapon` (`541290`) isn't in Android's source.
