# A DWARF local's type of another underlying type must be compiled: bool8 for bool goes either way, int32 for a 16-bit compare doesn't fit

Family: locals

**Symptom:** libGTASA's DWARF gives a local or parameter a type that isn't ours under another spelling but another
type (`bool8`, which is `unsigned char` here, for our `bool`; `int32` for our `int16`), so unlike a typedef respelling
([11-21-0401](2026-11-21-0401-libgtasas-dwarf-keeps-typedef-names-so-a-plain-int-there-backs-int-over-int32.md)) it
can move cl's bytes.

**Try:** compile each one; typ's sweep (#3670, ~7,400 functions with both DWARFs) found both outcomes:

- `bool` to `bool8` gave the same bytes for two locals set and tested in the function, which took the DWARF's type:
  `CObject::ObjectDamage`'s `hasExploded` (5a0d90, `xor bl, bl; mov bl, 1`) and `CPed::PreRenderAfterTest`'s
  `shadowAllowed` (5e65a0):

  ```cpp
  bool8 hasExploded = false;
  ```

  For a local that is returned it didn't: `RpGeometryReplaceOldMaterialWithNewMaterial`'s `retval` (734de0, DWARF
  bool8 at 1008) is 19 bytes off as `bool8` (the registers differ from the `numMeshes` load on), so it stays `bool`
  under FAKEMATCH #3324.
- `int16` to `int32` where PC compares the 16-bit value wasn't neutral: `CVisibilityPlugins::GetModelInfo`'s
  `index` (732260, DWARF int32 at 651) is 13 bytes off as `int32` (cl sign-extends the load, where PC reads and
  compares the word, `mov ax`/`cmp`), so it stays `int16`, tagged #3324:

  ```cpp
      // FAKEMATCH (#3324): libGTASA's DWARF declares index int32 (line 651); as an int32 the function is 13 bytes off
      // (cl sign-extends the load, where PC reads and compares the 16-bit word)
      int16 index = ATOMICPLG(pAtomic, m_modelId);
      if (index == -1)
          return NULL;
  ```

typ also listed 75 qualifier differences (a `const` or pointer shape, such as `float` against `const float` 23 times)
as leads, untouched (typ's `fm/typ/qual-leads.txt`).

**More outcomes (lds11, #3787).** lds11 compiled 11 of loc's "another underlying type" leads (`leads-underlying.txt`,
#3776) with the DWARF's types and Android's casts. Each kept the same bytes under cl 13:

- a pointer local's class type: `CVehicleModelInfo *` for `CBaseModelInfo *` with Android's cast
  (`SetUpDriverAndPassengersForVehicle`, carctrl.cpp:1421), `CLodAtomicModelInfo *` (Renderer.cpp:954),
  `CAtomicModelInfo *pModelInfo` (FileLoader_overlay.cpp:283), and `CPtrList *` for the list pointers
  (Renderer.cpp:1154, PedIntelligence.cpp:376);
- `const CVector &` for a by-value copy of a member read: `CPedGeometryAnalyser::ComputeEntityDirs`'
  `vEntityForward`/`vEntityRight = entity.GetForward()/GetRight()` (PedGeometryAnalyser.cpp:100-101);
- an enum type for an int local: `CTaskTypes::eTaskType newTaskType` (TaskAttack.cpp:6368, TaskPolice.cpp:1922);
- a char array resized within the same 4-byte-rounded size: `char name[21]` for `[24]` in
  `CFileLoader::LoadObjectInstance` (FileLoader.cpp:923), and `char StatsDate[9]` for `[12]` in
  `CMenuManager::SaveStatsToFile` (Frontend_PC.cpp:1018).

One wasn't neutral. `RwUInt16` for `RwInt32` on a `while (numMeshes-- > 0)` counter differs in all three MBR
`CustomPipeRenderCB`s (CustomBuildingPipeline.cpp:317/355, the DN and car env map copies). The DWARF's type there is
the MBR/OpenGL header's, so they stay `RwInt32`. `CalcColoursForPoint`'s `brightnessSetting` stays too: the DWARF's
`int` holds mobile's `MobileSettings::Get`, and `int` with PC's `< 256` differs.

**A trial with the wrong type can wrongly rule a form out (rvs, #3980).** `CTimer::Resume` (561a00) had an RV note
because rvn's trial of libGTASA's statement shape gave other bytes. That trial declared `time` as a `UInt32`. The
DWARF's `time` (decl_line 419) is a `uint64`, and with that type the same shape gives PC's bytes, so the note went
(Timer.cpp:181-182). Take the type from the DWARF before you call a form ruled out
([11-23-2320](2026-11-23-2320-an-rv-note-whose-premise-is-a-statement-form-holds-only-for-the-forms-tried-so-re-splice-it-with-the-dwarfs-type-and-both-senses-of-a-select.md)).
