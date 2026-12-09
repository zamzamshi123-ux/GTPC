# 2026-12-04: the "streaming memory bug" (GTA_FIXES, from SilentPatch, sp3, #5007)

**Done.** SilentPatch's "fixed an issue introducing graphical artifacts from ped animations with high RAM usage - the
so-called 'streaming memory bug'" (SilentPatch for GTA SA, MIT, by Silent, used with his permission), rewritten as
plain source under `GTA_FIXES` in `CClumpModelInfo::CreateInstance` (ClumpModelInfo.cpp).

**Cause, in our source.** For a skinned clump without a complex hierarchy, `CreateInstance` gives the hierarchy a dummy
animation (`RpAnimBlendCreateAnimationForHierarchy`) and calls `RtAnimInterpolatorSetCurrentAnim` on it. Its
interpolate callback, `RpAnimBlendKeyFrameInterpolate`, writes the identity into each frame, but SetCurrentAnim then
links each interpolated frame to its two key frames, writing RenderWare's two-pointer header
(`RtAnimInterpFrameHeader`) at the frame's start. The animation blending's frames (`RpHAnimBlendInterpFrame`) have no
such header: the two key frame addresses land on the rotation's `q.imag.x` and `q.imag.y`. As floats, low heap
addresses are tiny (1e-30 or so) and the rotation stays nearly the identity; once the heap reaches higher addresses (a
large streaming memory, a long session), they become sizeable numbers and a new ped's or object's first hierarchy
matrices are skewed until animations take over. The i386 ports met the same pointers as 1e18 and up (NaN matrices),
which #4843 cleared under `GTA_PORT` by resetting the rotations afterwards. SilentPatch replaces the call at 4c51a9 with
a copy of SetCurrentAnim without the linking.


**The change.** Under `#if defined(GTA_FIXES)`: after `RtAnimInterpolatorSetCurrentAnim`, every frame is
interpolated again with the interpolator's own callback and the same key frames, which writes the identity over the
two pointers. That leaves the frames SilentPatch's link-less copy of SetCurrentAnim leaves, without a copy of
RenderWare's function (whose `RtAnimInterpolatorInfo::animKeyFrameSize` the SDK's shipped header, which the game's
files include, comments out). The `GTA_PORT` reset stays for ports built without `GTA_FIXES`; with it, it rewrites the
identity already there.

**Checked** with a headless probe (the Linux port with the side-by-side scene hook, built with `GTASA_FIXES` on and
off, and the `GTA_PORT` reset taken out of the scratch tree so PC's behaviour shows): a male01 clump from
`CreateInstance` has frame 0's rotation (4.9e19, 4.9e19, 0, 1) without the fix, the 32 frames up to 4.9e19 from the
identity (the i386 heap's addresses as floats); with it, every frame is the identity (0, 0, 0, 1). On PC the heap is
lower and the error smaller: that it grows with the heap was read, not measured on PC.

**Next.** #5007's list.
