# 2026-11-15: #2648's textual-reference lever on seven RW colouring drafts (rwcol3)

**Tried:** the lever and its converse on 761170, 80e270, 7c90d0, 74ca90, 75e5e0, 7578c0 and 7c9680, against the SDK
objects with the logging VC6. Nothing matched; no draft's bytes changed.

- The SDK headers' function-like macros that name an argument twice (scan of rwcore.h, rpworld.h, rpskin.h): the COM
  macros, `_rwD3D9Set*Macro`, `RpGeometrySetFlagsMacro`, the cluster and texture setters. The drafts already use the
  ones that apply (the Lock/Unlock/GetDeclaration COM macros, RwD3D9SetVertexDeclaration/SetIndices, RpGeometrySetFlags).
- Copies VC6 folds don't count (symptom 2026-11-15-1530): 761170's atomic/world/sector/tie/lightTie locals and
  75e5e0's vertexStream give identical objects when written out.
- 761170: the SDK object splits lighting per arm (ebx in the atomic arm, edi in the sector arm, `mov eax, reg` at
  each arm's end). The arms as inlined static helpers returning lighting are worse (197 -> 216).
- 7578c0: a probe confirms rwcol2's requirement. With RpAtomicGetGeometry(atomic) as _rpD3D9AddDynamicGeometry's
  argument, geometry's first piece ends at the numMorphTargets tests and numStreams takes ebx from its defs as in the
  SDK object (90 -> 75 masked). But the SDK reloads geometry from its slot there, so the form isn't the original's.
- 75e5e0: the stride read through resEntryHeader->vertexStream[0] in the create or in vbSize is worse (79 -> 83).
- 7c9680: neither the AddDynamicGeometry probe (252) nor managed set through resEntryHeader (605) helps.
- 74ca90, 80e270 and 7c90d0: no macro or real local in reach of the recorded requirement.

Helper: build/rs/rv.py in the worktree (copied to helpers/rwcol3/), which compiles named variants of one function's
text with the logging VC6 and diffs each against the SDK object.
