# ClothesBuilder.cpp

#209: all 36 functions of `CClothesBuilder` match, from Android's source, with what PC does differently reversed from the
binary: textures come from the `.txd` files in `player.img` through the four special txd slots (`sub_5a4220`, and
`PutOnClothes` and `ConstructTextures` chain them), where Android has a texture database.

`WorkOutRatios` showed that `cl` makes up a calling convention for a file static, which looked impossible
(docs/symptoms). The `BlendTextures` clamp and `ConstructTextures`' frame are FAKEMATCHes, #795.

`PC_Scratch` isn't where Android's offsets say: the octree's pool is `&PC_Scratch[256]`, 0x400 bytes in.

Next: other chunks.
