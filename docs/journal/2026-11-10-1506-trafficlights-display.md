# CTrafficLights::DisplayActualLight matches

The last named function of trafficlights.cpp (#74), 2864 bytes, from Android's. It needed the colour tables
(`aTrafficLightColoursR`, `G` and `B`, Android's names and values: R at 8a6214 and G at 8a6218 in this file's data, B,
all zeros, at a9ad94 in `.bss`), and these changes from Android's, each one shown by the asm:

- no `MobileSettings` test on the lights;
- `BrightLightBase` initialised where it's declared (the original stores it before the first `GetMatrix`);
- the facing test is `bFacingCam ^ bObjectOrientationToCam` (`xor al, [esp + 27h]`);
- `LightState < LIGHT_OFF` where Android has `<= LIGHT_RED` (`cmp edi, 3; jae`);
- `MAX(50, c)` for all three point light colours;
- `lightMult` is a function static with Android's value (8a621c, in `.data`), not a local;
- the ground light's colours are `c * m_fLightsOnGroundBrightness / 10.0f * TrafficLightsBrightness / 8.0f`: the
  original reads both again for each colour and has one constant, `0.0125f`, which Android's inline getter (computed
  once and reused) doesn't give;
- the walk sign is an if chain on an `Int32` (the symptom file of this time);
- the midpoints are `(V1.x + V2.x) * 0.5f`: cl loads the second operand first, and the original loads V2.

The three placeholders left in the chunk (49e5e0, 49e5f0, 49e600: a getter, a member getter and a 12-byte copy) have
no references and no evidence of their class, so they stay in asm.
