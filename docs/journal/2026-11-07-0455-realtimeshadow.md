# 2026-11-07: RealTimeShadow from source

**Done:** 39 functions of #298 match. `CShadowCamera::SetCenter`, `MakeGradientRaster` and `DrawOutlineBorder` are drafts, and the 10 small
functions from `sub_706C10` on stay in asm, as nothing shows what they belong to.

**Learned:** this binary's shadows are simpler than Android's, and most of `CRealTimeShadow` and the manager were written from the asm. There are 16
shadows and not 40, `CRealTimeShadow` holds two `CShadowCamera`s by value, at 0x8 and 0x14, the manager has a flag at 1 for `ReInit`, and
`CShadowCamera::Update(RpClump *)` takes one argument. `RasterBlur` is real code here, and only a stub on Android.

**Decided:** `m_ResampleCamera` and `m_needReinit` are placeholder names. `CRealTimeShadow::Create` has three parameters, by its pushes and its `ret 0Ch`.

**Next:** the drafts' comments say what differs.
