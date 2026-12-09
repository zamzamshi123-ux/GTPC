# 2026-11-16: 761170, the light lists as one array (r761)

**Done**
- `_rxD3D9VertexShaderDefaultLightingCallBack` (761170, still a draft): 197 / 85 -> 7 / 0 against the SDK object
  (byte-identical to the exe; try-func against the exe shows the same five-line hunk). The three light lists are one
  array `lists[3]`, each arm keeps its own flag copied into lighting at its end, an `ltm` local at each of the four
  output calls, the spot cone's products as `(-cosAngle) * k` with z and w stored in each arm, and the light radius
  loaded first (`distance = light->radius; distance += sphere->radius;`). The draft's note says what each one does.
- The brief's new tools first: the rotor check (dcadac vs acaaac before, acaaac in both after), every order of the
  initial stores (desc bitfields, ambient, list counts: 6 each) and of the arm entries (24 and 6) on the old draft and
  the per-arm one (no change), the SDK's shared frame slots (curSector with radius, endLight with numRadius: the same
  scopes as ours; the frame matches exactly now), the block log (only the epilogue is copied, as in the SDK) and a
  masked read (it found the cone, z/w, push order and radius order statements).

**Learned**
- A named local struct's scalar field is a VC6 register candidate; an array element's field isn't (symptom
  2026-11-16-2330). That was the root of r76's "lit needs +22 / +26 with no code": with the array the atomic flag's
  prio is -10 against curLight's -44, and the sector one 15.
- r76's probe scaffold (three stores of the flag to a global) holds the colouring still, so statement forms can be
  checked under it before the colouring is solved: every form above was found that way (118 -> 84 / 14 with probes).

**Next**
- 761170's last 7: in the point count's bitfield store the SDK has desc in eax and the count byte in cl, ours ecx and
  al. Casts, `& 0xf`, a desc copy, the store's place, declaration orders and scopes in the output block, and every
  initial-store order don't move it. Kit: helpers/r761/ (paths point at .wt/r761) (vr.py + xf.py transforms, sc.sh cut compile,
  pp.py first-pass prios, col.py colour log).
