# VehicleAnimGroupData

Issue #285, all three functions match: `CVehicleAnimGroup::GetGroup`, and `ComputeCriticalBlendTime` and
`ComputeAnimDoorOffsets`, whose labels were placeholders (`sub_6e3c80`, `sub_6e3d10`).

Differences from Android, all from the asm. `GetGroup` lists the four align animations that Android leaves to its `default`, and
has no `default`, so `GETOUT_WINDOW` reads the index itself (`pow(2, 377)`). `ComputeCriticalBlendTime` has its cases in
the order of the blend times, and a list of animations that return 0, which is a table slot of its own apart from the
`default`'s. `ComputeAnimDoorOffsets` lists offset type 0 and has no `default`.

The animation headers (`AnimManager.h`, `AnimBlendHierarchy.h`, `AnimBlendSequence.h`, `AnimBlendKeyFrame.h`) are new and partial.
`AnimationId` only has its vehicle entries so far, from 351. `CAnimBlendSequence`'s flags are `uint16` bit fields, as nothing
else gave the shifted test its `GetKeyFrame` has, which is in the symptoms.

The array's static initializers (`CVehicleAnimGroup_init` at `853e20`, and `sub_856a60`) belong to `Game/Static initializers`, not to
this chunk, and stay in asm. The array is declared but not defined, as defining it broke the link (symptoms).

Next: `KeyFramesHaveTranslation` is a name of ours. The other inlined copies of `GetKeyFrame` should now come out right.
