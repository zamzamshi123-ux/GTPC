# A cross-audit of the other fleet's merged PRs runs each squash against its parent and reads a fitted order against libGTASA's definition lines

Family: tools

**Symptom:** a merged PR from another fleet says "same bytes, every gate green", and a fitted order or include line in
it reads as backed. Nothing re-checks it, and its numbers become the next PR's base.

**Try:** aud139's method (#3751
[7250604342](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7250604342); zsrv's scratch
`fm/aud139`, kit `run.sh`/`chain.sh`), on the maintainer fleet's #4350, #4352 and #4353:

- **A chain of full runs**, one worktree, serially, each tree detached at its squash commit and compared with its
  parent's run: build.py `matches` twice, `try-func.py --all`, `--nonmatching`, check-relocation, data-coverage,
  bssdump, strict, crX `cwprobe --full`, `link7.py --compare`, cen6's copies, the LINK 7 image, pairreg, a map grep
  and objcmp. About 25-42 minutes a tree.
- **The evidence by hand:** every address in the PR's comments by objdump of the original; each moved definition's
  line in libGTASA's DIEs (theirs, armv7 and arm64); and Android's text with `git log -S`, to tell an Android line from
  a PC form added later.

**What it found.** All three are sound: the gates are green and the figures are the PRs' own (copies
230 → 222 → 220 → 217, image 88,842 → 87,781 → 87,701 → 85,320). Two points, posted:

- **#4350's Placeable.cpp** (src/Game/Core/Placeable.cpp:331-352) puts FreeStaticMatrix and the destructor ahead of
  AllocateStaticMatrix. libGTASA (theirs) and Android have AllocateStaticMatrix :513, AllocateMatrix :546,
  FreeStaticMatrix :578, RemoveMatrix :590 and `~CPlaceable` :394. So the fitted order reverses a DWARF order, and the
  comment doesn't say so, where #4324 had kept libGTASA's order among moved functions. aud139 suggested a comment
  naming :578, or a ruling on whether such an order needs a tag. Not answered yet.
- **#4352's Quaternion.h include** also moves two pairs it doesn't list (entryexits' CVector2D() and
  EnableControlsPedCode, AnimManager's GetLinkPtr and GetFirstAssocGroup), both toward the original's order.
- Not posted: script.cpp's "(Android has it at its script.cpp:30)" is PC's old place, between General.h and Pad.h, so
  Android doesn't back that move. The line is copies-only, which is fine, but the parenthesis can read as backing.

So for a fitted order, check it against libGTASA's definition lines as well as the original's addresses: a form can
be right for the layout and still reverse the DWARF without saying so.

**A fitted order can be replaced by the backed one for nothing** (hdl, #4378, merged 17:48Z; #3750
[7259798337](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7259798337); zsrv's scratch
`fm/hdl`, `kit/uc.py`). #3767 had put handy.cpp's definitions in the original's emission order. libGTASA's armv7 DWARF
(theirs; the handy.cpp CU's subprogram decl_lines, `fm/hdl/handy-cu-arm7.txt`: CreateDebugFont 60 ... GetFirstTexture
275, cbsCalcMeanBSphereCenterCB 299, RadiusCB 330, RpClumpGetBoundingSphere 380, GetSkinHierarchy 433, ...,
SkinGetBonePositions 564, SkinSetBonePositions 654, SkinGetBonePositionsToTable 697, AtomicRemoveAnimFromSkinCB 776,
... FindHash 1514) is Android's handy.cpp order minus GetSecondObject*, which PC lacks, and it's also our order before
#3767. In that order handy.obj is identical to main's but for the timestamp and file-name strings: same COMDAT order,
symbols, disassembly and section bytes, and every LINK 7 figure the same (own 4, `.text` 99.29%, seq3 164, image
39,899 on its base). So check whether the backed order already gives the layout before keeping a fitted one: here it
does, because the original's last five functions are held, and held functions take the later pass in key order:

- RadiusCB inlines CVector::Magnitude (src/Game/Maths/Vector.h:28), which inlines MagnitudeSqr, defined after the class
  (:185): HD1's "inlining a later inline" hold
  ([the header-inline file](2026-11-29-1813-a-header-inlines-copy-moves-only-with-its-bodys-parse-place-or-a-hold-and-a-precompiled-getter-holds-an-in-class-caller-only-below-a-small-il-gap-so-handy-and-script12-have-no-source-form.md)).
  RpClumpGetBoundingSphere takes RadiusCB's address, so it waits behind it. Diagnostic h2, `PQ.Magnitude()` written as
  `CMaths::Sqrt(PQ.MagnitudeSqr())`, brings both into pass 1 after CenterCB.
- The three Skin* functions inline GETATOMICFROMCLUMP and GETANIMHIERARCHYFROMSKINCLUMP (src/Game/RwStuff/handy.h:57,
  :77), header bodies that call own functions defined later in the unit (GetFirstAtomic,
  GetAnimHierarchyFromSkinClump): a forward call holds the inline. h3, with direct calls, brings them into pass 1;
  h4, both changes, gives no later pass and 5 own out.

Any order that keeps those five in their relative order gives the same object, so the predictor gains nothing; what
changed is that the order is now backed rather than fitted.
