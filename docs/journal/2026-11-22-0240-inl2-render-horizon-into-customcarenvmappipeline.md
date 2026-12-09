# 2026-11-22: #3751 (inl2) CClouds::RenderHorizon and IsEnvirinmentMappingSupprted into CustomCarEnvMapPipeline.cpp

**Done:** the two functions clouds.cpp defined at 5d8870 and 5d8980 are CustomCarEnvMapPipeline.cpp's now. The original
has them between that file's CalculateEnvMapTransScale (5d8590) and GetFXMatEnvTexture (5d89d0), in the run of its own
code, and the light RenderHorizon fills (`specularLight`, c02cb0) is the first of that file's .bss. Their config/matched/
rows and their four labels moved with them. The constants they use (`__real@3e800000` and the rest) are first defined
by earlier objects, so no data row moved. `link7.py --compare` on main after #3781: COMDATs from another object 1,224
to 1,112, functions out of place 910 to 908, objects out of order 150 to 149. No byte changed.

**Learned:**
- The file's stand-in D3DLIGHT9 already had the SDK's types, with `Direction` as a D3DVECTOR. clouds.cpp's copy had
  typed it RwV3d so that `specularLight.Direction = dir;` compiled from a CVector. D3DVECTOR has no conversion from
  CVector, so the code copies the three floats. cl compiles that to the same three register moves after
  `CVector::Normalise` as the struct copy, so no stand-in type needed changing.
- The SDK's own d3d9.h can't replace the stand-ins in this file: d3d9caps.h's `MaxTextureBlendStages` is a DWORD, and
  IsEnvirinmentMappingSupprted compares it signed (`cmp [eax+94h], 1; jle`). With the SDK's type that needs a cast that
  nothing backs. The stand-in D3DCAPS9 (now in this file, with the comment saying why) keeps it an Int32.

**Next:** CTaskComplexLeaveCarAndDie's three, inline in TaskCar.h, if a backed count payment exists for Camera.cpp.
