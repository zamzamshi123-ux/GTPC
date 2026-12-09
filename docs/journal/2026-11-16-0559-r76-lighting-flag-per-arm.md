# 2026-11-16: r76, the vertex shader lighting callback's flag per arm

**Done:** `_rxD3D9VertexShaderDefaultLightingCallBack` (761170, 197 / 85). I used the VC6 colour log with
vc6spill's `sphook` (restored afterwards; the logging C2's sha256 is unchanged) and rwcol's harness, and compared
against rpworld's d3d9vertexshader.obj. It doesn't match. The draft gets an `(r76)` note; the code is unchanged.

**Learned:**
- #2791's three constant pieces can't be the neighbour: the -5 one is in the output section, which doesn't overlap
  curLight. Only lighting holds ebx across the SDK object's atomic sector loop, so lighting itself must outrank
  curLight.
- One flag per arm, copied into lighting at each arm's end, gives the SDK object's `mov eax, ebx` join. With probes
  in the atomic inner loop and in both sector loops it gets to 118 / 47 (both arms' first loops match). The probes
  are stores, though, and no code-free reference reaches VC6's prio count. Symptom
  2026-11-16-0559-vc6-removes-code-free-references-before-it-counts-priorities.

**Next:** find a source shape in which the case blocks (`lists[n++] = light; flag = TRUE;`) count more ranges, or
in which curLight is referenced in fewer heavy blocks. The output loops' known differences (push order, fchs) still
need their own forms. Kit: build/r76/ in the r76 worktree (v1-v5 specs, pr.sh prints the key prios), also copied to
~/.cache/gtasa-pc/helpers/r76/.
