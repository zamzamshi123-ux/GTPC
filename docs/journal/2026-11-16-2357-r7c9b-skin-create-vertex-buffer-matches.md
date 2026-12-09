# 2026-11-16: r7c9b, _rpD3D9SkinAtomicCreateVertexBuffer matches

**Done.** 7c9680 matches its SDK object (rpskin.lib's skind3d9instance.obj, byte-identical to the exe), building on
#2964. It's accepted with three invented parts, all in the CPU-skinned branch and tagged under cleanup #2971.

- #2964's last two masked instructions were the normals' `stride += 12`: the SDK object adds to memory
  (`add [ebp+8], eax`), and ours loaded, added and stored through esi. The Offset read through `vertexStream[stream]`
  gives the SDK's `mov si, ax`, so the Offset is now the stride's read (as the other blocks write it), not
  `sizeof(RwV3d)`. The stride goes through `[stream]` too, not `->`.
- The fix was `declarationIndex++` ahead of the stride and flags updates, the order the prelight block has. The
  incremented index holds esi across the updates, so no register is free and VC6 writes the memory add (symptom
  2026-11-16-2357). With the increment after them it's 6 masked off.
- Still needed and tagged: `stream = 0;` with `[stream]` (through `[0]` or `->` VC6 folds the 12: 59 off), the
  increment's place, and the positions' `declarationIndex = 1;` ahead of the stream stores (2 off after them).
- Kit: helpers/r7c9b/ (r.py and the cut-copy compile from r7c9; x/run.py runs a dict of variants and logs scores).

**Next:** a natural form of the CPU-skinned positions and normals that gives the same three instructions would close
#2971.
