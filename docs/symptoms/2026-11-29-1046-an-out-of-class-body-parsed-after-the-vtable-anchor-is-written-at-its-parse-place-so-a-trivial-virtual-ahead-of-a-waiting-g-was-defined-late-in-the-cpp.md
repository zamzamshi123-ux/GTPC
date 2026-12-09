# An out-of-class body parsed after the vtable anchor is written at its parse place, so a trivial virtual ahead of a waiting `??_G` was defined late in the `.cpp`

Family: classes

**Symptom:** a class's trivial in-class virtuals (`{}`, `{ return 0.07f; }`) that refer to nothing come out in our
object in the constructor's vtable group, and in the original's a round late, right ahead of a waiting `??_G`.
Bmx.obj's CBmx::FindWheelWidth and CBmx::BlowUpCar (src/Game/Vehicles/Bmx.h:34, :37) are at 6c0550 and 6c0560 in the
original, after GetFrameOffset (6c0500) and ahead of `??_GCBmx` (6c0570), and in ours in the group: 2,827 bytes of
LINK 7's image, the largest "no form" object in
[doc74's split](2026-11-29-0628-when-the-image-census-runs-out-of-unclaimed-work-split-it-by-what-would-move-each-byte-and-treat-proved-blocked-as-blocked-only-under-todays-rules.md).
[vtx's group rule](2026-11-29-0628-the-first-function-that-stores-a-vtable-anchors-its-group-of-inline-virtuals-in-definition-order-and-each-member-waits-by-its-own-key.md)
has nothing that holds them.

**Try:** nof's rules (#3750 [7253436349](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7253436349);
zsrv's scratch `fm/nof/t`, 22 real cl 13 black boxes, `/O2 /Gy /GX /MT /J`, a real `/Yc` + `/Yu` `.pch`, README.txt
there). The model is Bmx's: a base with in-class `{}` and `{ return false; }` virtuals, a middle class with all four
out of line, and the unit's class with an out-of-line constructor first (the anchor) and one function that waits.

- **R1. Nothing in a reference-free in-class virtual's body or declaration holds it.** None of these moved FindW or
  BlowUp out of the group: the literal written `0.07f`, `0.07`, or used earlier by a global; `{ return; }` for `{}`
  under `/GX`; a pure base declaration, or same-name in-class bodies in both bases; default arguments, no `virtual`,
  `inline`; declaring the two first (the group stays in definition order); a `delete[]` user (`??_E`); `#pragma
  auto_inline(off)`, `inline_depth(0)`, `code_seg`, `optimize("g", off)`; multiple inheritance (only the adjustor
  thunks go late).
- **R2. A class body in the `.pch` makes its whole group wait, or none of it** (p1/w1, w2): it's a threshold on the
  anchor's offset against the members' `.pch` keys, so it can't split FindW and BlowUp from SetUp and Burst.
- **R3. An out-of-class body parsed after the anchor is written at its parse place.** Parsed after the unit's last
  first-pass function, that's the end of pass 1, which is "ahead of the waiting `??_G`". w0 has the four in class:

  ```cpp
  struct X : B { int x; X(int); virtual ~X(); virtual void PC(); void own();
    virtual void PR();
    virtual float FindW(bool) { return 0.07f; }
    virtual bool SetUp(CColModel*) { return false; }
    virtual bool Burst(unsigned char, bool) { return false; }
    virtual void BlowUp(CEntity*, Bool8) {}
  };
  void later();
  X::X(int a) : B(a) { x = a; ext(a); }
  X::~X() { ext(2); }
  void X::PC() { ext(3); }
  void X::own() { later(); ext(4); }
  void X::PR() { ext(5); }
  void later() { ext(6); }
  ```

  and gives `X() ??_7X FindW SetUp Burst BlowUp ~X PC PR later ??_GX own`, ours. o4 declares FindW and BlowUp only, and
  defines them at the end of the unit:

  ```cpp
  inline float X::FindW(bool) { return 0.07f; }
  inline void X::BlowUp(CEntity*, Bool8) {}
  ```

  and gives `X() ??_7X SetUp Burst ~X PC PR later FindW BlowUp ??_GX own`, the original's shape. Right after the
  constructor (o3) they come out after the group, at their place; vtx's f1 only tried bodies parsed before the anchor,
  which go to the group's end.

So the original never held the pair: its text defined both out of class, late in Bmx.cpp. Bmx's last first-pass
function is GetFrameOffset, and PreRender, ProcessBunnyHop and ProcessAI wait. Bike.cpp fits: CBike::FindWheelWidth
is its last function (src/Game/Vehicles/Bike.cpp:3685, and Android's), right before `??_GCBike` (6b8940, 6b8950), and
Bike.cpp and Automobile.cpp define their BlowUpCar, SetUpWheelColModel and BurstTyre overrides out of line.

**Measured, not landed.** nof's trial (`fm/nof/trial.diff`) makes the two declarations in Bmx.h and appends both
bodies, plain non-inline definitions, to the end of Bmx.cpp with a layout comment. A scratch compile gives Bmx.obj
out 2 → 0, GetFrameOffset, FindWheelWidth, BlowUpCar, `??_G`, ProcessBunnyHop, PreRender, ProcessAI, as the
original's 6c0500-6c1470. On 3e7a0d1db: build.py `matches` (also after the relinks), own 4 = 4 (the two are now own
functions, in place), `.text` in place 0x422e80 → 0x4239fc, seq3 167 → 165, strict at address 19,788 → 19,797 and
exact 18,583 → 18,595, image **42,014 → 39,193** (-2,821; patched 40,468 → 37,647). try-func `--all`,
`--nonmatching`, check-relocation, cwprobe, pairreg, objcmp and bssdump weren't run, as nothing landed. Bmx.h's 10
other readers don't write CBmx's vtable.

**It isn't backed.** libGTASA (theirs, armv7 DWARF) has the declarations at its Bmx.h:42 and :45 and the bodies' line
rows there too (42:43, 45:74, one-line in-class bodies), and Android's Bmx.cpp has no definition. So the form is
readable, two ordinary member definitions in their class's own `.cpp`, but contradicts the mobile text. nof asked
whether it lands untagged ("readable is enough", the 12:43Z layout-fitted order) or as a FAKEMATCH; the same answer
covers Vehicle's GetHeightAboveRoad (src/Game/Vehicles/Vehicle.h:385, about 226 B, libGTASA's Vehicle.h:565, theirs).
Not answered yet.
