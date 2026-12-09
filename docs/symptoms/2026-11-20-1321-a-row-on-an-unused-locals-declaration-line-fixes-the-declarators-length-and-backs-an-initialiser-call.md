# A row on an unused local's declaration line fixes the declarator's length, and backs an initialiser call

Family: locals

**Symptom:** libGTASA's DWARF has an unused local our text lacks (no location), and its declaration line has rows,
at columns that a bare declaration can't explain. Ours has a bare call statement there.

**Try:** read the columns as the right-hand side of `T name = `. A row there is the initialiser's, and the length of
the text before it fixes the declarator. nol (#3587) found two, both landing with the same bytes:

- `NewTileRendererCB` (53d950, Main.cpp): rows 1852:26 and 1852:49 are the call and `Scene.world` after the
  24-character `\tRpWorld *CamTileWorld = `:

  ```diff
  -    RpWorldAddCamera(Scene.world, Scene.camera);
  +    RpWorld *CamTileWorld = RpWorldAddCamera(Scene.world, Scene.camera);
  ```

- `CEventGunAimedAt::ReportCriminalEvent` (4b09e0, Events.cpp): row 5710:26 is the call after
  `\t\tbool bPoliceDontCare = `, in the `if`'s block:

  ```diff
       if (IsCriminalEvent())
  -        CPedType::PoliceDontCareAboutCrimesAgainstPedType(pPed->GetPedType());
  +    {
  +        bool bPoliceDontCare = CPedType::PoliceDontCareAboutCrimesAgainstPedType(pPed->GetPedType());
  +    }
  ```

A local declared with no initialiser leaves its line without rows
([11-20-0709](2026-11-20-0709-a-dwarf-local-whose-declaration-line-has-no-row-and-no-inlined-call-was-declared-then-assigned-later.md),
[11-20-1049](2026-11-20-1049-a-rowless-declaration-line-isnt-evidence-alone-a-calls-bl-row-on-a-later-line-is.md)),
and an assignment's row sits right after `name = `
([11-20-0710](2026-11-20-0710-an-inlined-calls-call-line-places-an-assignment-and-locals-on-one-declaration-line-are-one-declaration.md)).
Here the value is unused, so the rows are the only trace of the initialiser. The other way round, a declaration line
with neither a row nor an inlined record backs no initialiser: nol took `CEventDamage::AffectsPedGroup`'s
`const float fDist = vDiff.Magnitude();` (2513, const, no location), copied from AffectsPed, back out.
