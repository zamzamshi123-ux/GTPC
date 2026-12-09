# One variable in three slots is three variables: declare them per case

Folded into docs/decompiling.md#the-stack-frame on 2026-11-15.

Family: locals

**Symptom:** a draft's frame is bigger than the original's (0x5c against 0x50 in `D3D9RasterClearGeneric`, 4caea0), and
reading the original's offsets case by case shows what our text has as one variable in a different slot in each case:
the colour cases' `d3dColor` is `[esp + 28h]` in the camera case, `[esp + 20h]` in the texture case and `[esp + 24h]` in
the camera texture case, and `pixels` (the lock path) shares the surfaces' slot. cl 13 gives each variable one slot, so
a variable can't move between cases; that's several variables of the same name, and the packer
([the stack frame](../decompiling.md#the-stack-frame)) puts slots of variables never live together in one place.

**Try:** declare the locals in each case's own block (`case rwRASTERTYPECAMERA: { RwRGBA color; RwUInt32 d3dColor; ...
}`), and the ones only one path uses in that path's block. 4caea0 went from a 0x5c frame to the original's 0x50, every
slot the original's, and from 105 to 72 masked instructions (`rank-drafts.py --stack`, with the texture case's
ColorFill path also leaving the switch by a `break`, so that cross-jumping keeps its copy). The
order of the slots then follows the list's references as usual, so a variable that's still a slot off is one reference
off (here `pixels`, which the original reads from memory once per fill loop).
