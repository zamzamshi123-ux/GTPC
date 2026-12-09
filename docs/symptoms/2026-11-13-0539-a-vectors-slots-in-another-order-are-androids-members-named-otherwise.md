# A vector's stack slots in another order are Android's members named otherwise

Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.

Family: locals

**Symptom:** a draft works out a local vector's members in the original's order only with its statements reordered
against Android's (x, z, y where Android's has x, y, z), and still has pairs of stack slots swapped that no declaration
order, block or bracket moves. `CBulletTraces::AddTrace` (723750): Point1InCamSpace and Point2InCamSpace, three pairs of
slots.

**Try:** write down which slot each member has in the original and read them as one vector: `[esp+4]`, `[esp+8]` and
`[esp+0xc]` held Point2's right, up and forward dot products, and `[esp+0x10]` and `[esp+0x14]` Point1's right and up
ones (its forward one stays on the x87 stack, and its slot at `0x18` is never written). cl keeps a split vector's
members at their own offsets, so that's x, y and z: this build's code has y up and z forward, where Android's has y
forward and z up. With the members renamed (`.y` for GetUp(), `.z` for GetForward(), and every later use swapped with
them: the sign test and `Inter` on `.z`, `Dist` from `x` and `y`) the statements are in member order again and every
slot is the original's. So when statement order had to be changed to follow the original and slots still differ, check
whether the original's slots, taken as a vector, name the members another way than Android's source.
