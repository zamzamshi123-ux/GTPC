# PC's bytes rule a DWARF local out only when cl 13 would keep it at every place its scope allows

Family: locals

**Symptom:** libGTASA's DWARF declares a local our text lacks, Android's text has it, and declaring it at its DWARF
line changes cl 13's bytes. Is it a FAKEMATCH tag (the original had it, cl needs ours without it) or an RV note (PC's
source didn't have it)?

**Try:** ask whether the bytes rule the local out, trying it at every position the DWARF scope allows that doesn't
contradict the declaration line:

- **The bytes rule it out: RV note.** PC's `CRGBA::CRGBA(r, g, b, a)` is out of line (7170c0, color.cpp), so an
  unused `CRGBA x(r, g, b, a)` is a call cl 13 keeps wherever it's declared: if PC's source had the local, PC's bytes
  would have that call. Where they don't, PC differs from Android's text. It's the call, not the stores: with an inline
  constructor cl 13 drops an unused local entirely (aud25, a local class with CRGBA's inline body in AddRain: 0
  failed), so the same argument doesn't hold for a type whose constructor is inline. That includes CRGBA's own
  default constructor, and any constructor in the unit that defines it. Which constructors cost a call is in
  [11-22-2235](2026-11-22-2235-a-constructor-costs-a-call-only-outside-its-own-unit-and-config-matcheds-ctor-rows-include-header-inline-copies.md),
  along with ool's (#3846) eleven further notes. nol7
  (#3823) noted six this way, on the coordinator's correction after first tagging them: CExplosion::Update's
  `dummyColor` (DWARF 1024, +14 bytes, Explosion.cpp:149), CPed::ProcessBuoyancy's `dummyColor` (2728, +210,
  Ped.cpp:1272), CPed::PlayFootSteps' `colSand` (4877, +24, Ped.cpp:2236), CAutomobile::UpdateWheelMatrix's
  `rgbaSplashWaterColor` (6917, +72, Automobile.cpp:5618), CPostEffects::Render's `fogcol` (2640, +11,
  PostEffects.cpp:611) and CWeather::AddRain's `dummyCol` (1208, +3, weather.cpp:674):

  ```cpp
        // RV: libGTASA declares unused CRGBA dummyColor (DWARF line 2728); declared, it calls PC's out-of-line
        // CRGBA::CRGBA(r, g, b, a) (7170c0), and PC's code here makes no such call, so PC's source didn't have it
  ```

- **The bytes don't rule it out: `FAKEMATCH (#3818)` tag.** A different allocation or schedule, with no code the
  original would have to contain, is what cl does with the original's text. CPickups::DoPickUpEffects' unused `bool
  bDoLightEffect` (DWARF 2147, const 1) moves a spill slot from `[esp+0x10]` to `[esp+0x14]` at all six positions, 8
  bytes from +258 with no store added (nol8, #3825, pickups.cpp:593 (at 6621b8cec)). SetupLighting's `float LightMult`
  takes a stack slot (nol7, Renderer.cpp:660 (at 7d96be762)). And where any position gives PC's bytes, nothing is ruled
  out either: CWeaponEffects:: Render's `m_fSpread` (DWARF 385) is 10 bytes off from +a10 at its block's start, but the
  same bytes after the inner if/else or at the block's end, places its declaration line rules out (rct, #3820,
  WeaponEffects.cpp:214 (at 6621b8cec)).

It's the same line rct drew for forms
([11-22-1800](2026-11-22-1800-a-kept-form-that-libgtasas-rows-or-dwarf-contradict-gets-a-fakematch-tag-unless-pcs-original-plausibly-differs.md)):
a plain note needs a reason PC's original differs, and "cl gives other bytes" alone isn't one. A CRGBA that PC does
store in place, written as a `CRGBA` constructor call, is the other case: a tag
([11-20-0306](2026-11-20-0306-a-dwarf-crgba-local-where-pc-stores-the-four-bytes-stays-tagged-as-pcs-crgba-constructor-is-out-of-line.md)).
Where older RV notes stand on byte differences alone is still open on
[#3818](https://github.com/Almamu/gtasa-pc-matching/issues/3818).

Since the maintainer's 2026-11-24 "Readable is enough" ruling ([CONTRIBUTING.md](../../CONTRIBUTING.md)), a readable
form that libGTASA or Android contradicts needs no FAKEMATCH tag, and the tags here that rest only on that are
history. The evidence is still how to read what the original wrote.
