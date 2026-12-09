# An aligned frame that hangs on one sum is a product the original kept in a local

Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.

Family: locals

**Symptom:** yours opens `push ebp / mov ebp, esp / and esp, 0FFFFFFF8h` and the original has a plain `sub esp`, with
an 8-byte struct local (here a `D3DLOCKED_RECT`) whose address is passed and whose member is read in loops. The frame
log shows every variable with `align=4`, so the alignment isn't the struct's own. In `_rwD3D9NativeTextureGetSize`
(4cd360, #93) it hung on one reference: taking out only `lockedRect.Pitch` in the cube loop's
`faceSize += sizeof(RwUInt32) + lockedRect.Pitch * desc.Height;` gave the plain frame, while taking out any or all of
the other three `Pitch` reads kept the alignment. The operand order, a cast, the arms turned round, the loop as
`while (levels--)` and the locals' signedness changed nothing.

**Try:** the product in a local of its own, assigned in each arm and added once after the `if`:

```c
if (rasExt->compressed)
{
    levelSize = (desc.Height >> 2) * lockedRect.Pitch;
}
else
{
    levelSize = lockedRect.Pitch * desc.Height;
}

faceSize += sizeof(RwUInt32) + levelSize;
```

which `_rwD3D9NativeTextureWrite`, next to it, already had. The frame came out plain and the function matched, as did a
`?:` in the sum (one instruction off). So when one statement's form decides the alignment, look for the same
computation elsewhere in the file and take its shape.
