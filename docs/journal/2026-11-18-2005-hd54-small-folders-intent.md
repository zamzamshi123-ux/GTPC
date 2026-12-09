# 2026-11-18: the smaller Game folders state their intent (#3106)

**Done:** the bare numbers Android names in the smaller Game folders became the names (#3106, part of #3105):
- win/osw.cpp: `gGameState`'s values, from a new win/GameState.h with Android's (the DWARF's anonymous enum,
  GameState.h:26).
- Clothes: OctTree.h gets Android's `OCTTREE_NUM_CHILDREN` and `OCTTREE_COLOUR_BITS` for OctTree.cpp's loops and shifts;
  ClothesBuilder.cpp names the clothes parts (`CLOTHES_*`, `CLOTHES_MAX_MODELS`) and `BODY_MUSCLE`.
- Ragdoll: IKChain.cpp the frame flags, the IK manager's slots (`IK_SLOT_LOOK_AT`, `IK_SLOT_POINT_ARM`, Android's
  `#define`s, added to TaskBasic.h beside `CTaskSimpleIKManager` as Android has them) and the gang anims; BoneNode.cpp
  `BONETAG_HEAD`.
- Event/Events.cpp the char types, `STATUS_GHOST`, `CPedGroupMembership::LEADER`, the body parts, the scanner size and
  the damage event's `ANIM_STD_PED`/`ANIM_STD_NUM`; EventHandler.cpp `PEOPLE_KILLED_BY_PLAYER`.
- Text/messages.cpp the big-message rows and `MAX_NUM_BIG_MESSAGES - 1`; Buildings/IplStore.cpp `CLEAR_SCREEN`.

**Learned:** messages.h is read by Camera.cpp (518500), so the rows past `BIG_MESSAGE_TITLE` are a local enum in
messages.cpp; Android has one row more than this build, so `NUM_BIG_MESSAGE_ROWS` (8 there, 7 here) isn't used.
Events.h's `MAX_QUEUE_SIZE` would be a class enumerator in a header PedGroup.cpp reads before TaskBasic.h (5f8180), so
the inform queues' loops keep 8.

**Decided:** names only from Android's text, each checked by value against our headers before it went in.
