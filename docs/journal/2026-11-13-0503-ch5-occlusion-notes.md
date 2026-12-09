# 2026-11-13: occlusion.cpp: what the logs say about its two drafts (ch5)

**Done** (#308): nothing matched. Notes added to both drafts.

- `COccluder::ProcessOneOccluder` (71e5d0), 191 bytes: with `/J` its `FacesUsed++` is the original's `inc byte ptr` now,
  so two places are left. The EH state store after the first matrix product sits on a scheduler region's edge (nodes
  80 and 81 of 82: the store, then the `lea` of `ZRot`, equal priority, so block order), where the original has `lea`,
  store, `push`, `push`. One bracket pseudo-instruction in each of `GetRotX`, `Y` and `Z` (in place of the brackets
  round `GetRotX`'s call) starts the next region at the store, which then gives `lea`, `push`, `push`, `lea`, `push`,
  store: the store's priority is below the pushes', so neither break is the original's. Not kept. The face tests'
  third group reloads `[4]` after each call where the original holds it in `bl`; the operands' order in the twelve
  tests changes nothing.
- `CEntity::IsEntityOccluded` (71fae0), 1055 bytes: 0 to 32 dead locals change nothing, so it isn't a count. The
  allocator's log takes the occluder's address before the col model and gives it `edi`; the original has the col model
  there and the occluder in `ebp`.

**Next:** for `IsEntityOccluded`, a form that refers to the col model more often than to the occluder inside the loop
(Android's text is what's there). For `ProcessOneOccluder`, what puts the `lea` of `ZRot` ahead of the EH store in the
block's own order.
