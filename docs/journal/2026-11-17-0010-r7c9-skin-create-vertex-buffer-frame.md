# 2026-11-17: r7c9, _rpD3D9SkinAtomicCreateVertexBuffer frame (draft, notes)

**Done.** 7c9680 against its SDK object (byte-identical to the exe): 246 -> 33 instructions off, 74 -> 2 masked,
71 -> 2 with every esp offset masked. Still a draft.

- The frame came from the base registers, not from the slots: the SDK object's create loop and base-index loop
  address the streams through resEntryHeader (edi), and ebp goes to n. A per-pass `vertexStream =
  &resEntryHeader->vertexStream[n]` in the create loop and `resEntryHeader->vertexStream[0]` in the base index give
  the SDK's slot order and numStreams in memory (symptom 2026-11-17-0010).
- #2953's rule 1: the one-stream call's product is the create loop's `size`, one function-scope variable; that fixes
  that call's registers.
- With the frame fixed, #2941's at-push texCoords read and the `stream = 0;` store in the CPU normals both help
  (X 36 -> 27 -> 8; the Offset as sizeof(RwV3d) and the stride through `vertexStream->` take it to 2). Those
  CPU-normals forms aren't backed; the notes say so.

**Next:** the one requirement left: the SDK reads the CPU normals' Offset as the stored 12 (`mov si, ax`) but does
not forward that store into `stride += 12` (`add [ebp+8], eax`). Every form tried folds it or forwards the register.
