# baworobj.c: the plugin offsets aren't static

#344: making `cameraExtOffset`, `atomicExtOffset`, `clumpExtOffset` and `lightExtOffset` plain globals rather than statics
took six drafts to matching at once: `WorldInitCameraExt`, `WorldCopyCameraExt`, `WorldInitAtomicExt`, `WorldInitClumpExt`,
`WorldInitLightExt` and `RpWorldRemoveCamera`, which add the offset to the object once instead of folding it into each
address. The aliases go by their plain names now.

14 stay as drafts. `WorldCameraBeginUpdate` and `WorldCameraEndUpdate` are left with the tail call's argument store
scheduled later than the original's.
