# An inline budget that fits shows a shared start was out of line, but not how many functions it was or what they return

Family: calls

**Symptom:** a VC6 caller's expansion verdicts are solved exactly by a split of its shared start into N plain statics
with given return types, and the split is landed untagged as the original's. In d3d9rendst.c (#2167, vch's #4126),
`_rwD3D9RenderStateOpen` (7fcac0) and `_rwD3D9RenderStateReset` (7fd100) share a cache-clearing start. vch wrote it as
four statics returning `RwBool` (`D3D9ClearCacheRenderStates` and three more, d3d9rendst.c:448 on), whose sizes
100, 100, 24 and 58 leave Open's budget at 1290, inside the 1287 to 1291 its sixteen `RwD3D9SetRenderState`
expansions need.

**Try:** ask what the budget actually fixes, and look for other evidence for the rest. aud58 (#4133, 2026-11-25) found:

- **The budget fixes a total, not a shape.** Each `return TRUE;` costs 3 nodes (2 plus the constant) and a closing
  `return;` 1, so other mixes reach the same budget. Only the render-state and texture-stage clearers returning TRUE,
  the other two void, and Open's `if (stage)` test bare also gives the whole file 0 failed.
- **The bytes show no boundary.** Open schedules the four parts together, with `ebx = -1` and `edx = 0` shared across
  them and every push in its prologue. The SDK object has no copy and no `$L` labels for them. libGTASA has no D3D9
  driver, and its `_rwOpenGLSetInitialRenderState` has no cache clearer.
- **The return type was borrowed.** No caller reads the `RwBool`. The pattern it was copied from, d3d9device.c's
  out-of-line D3D9ClearCacheShaders (7f6b00) and D3D9ClearCacheMatrix (7f6b40), is void in the exe (it returns with
  whatever is left in `eax`).

So the start being a function is shown: written out in both callers it doesn't fit the budget. But how many functions
it was and what they return is chosen by the budget (the one `__inline` it was before #4126 fit too), and that is
steering. The split stays as the most
readable fit, with `FAKEMATCH (#2167)` back on it (comment-only, same bytes). Compare the four signs that do show a
function ([11-25-1543](2026-11-25-1543-vc6-pushes-callee-saved-registers-after-an-early-return-in-written-out-code-too-so-only-labels-argument-order-t-parameters-and-frame-regions-show-an-expanded-copy.md)):
#2547's helpers have them, and #2167's split has none.

aud58 also confirmed vch's offer thresholds independently: a static referred to once is offered at 374 nodes; one
referred to more than once is offered at 174 and refused at 175 and 176; `__inline` is offered at 374 with two callers.

**Issues:** #2167 reopened (proved budget-chosen; stays tagged until something shows the count or the returns).
