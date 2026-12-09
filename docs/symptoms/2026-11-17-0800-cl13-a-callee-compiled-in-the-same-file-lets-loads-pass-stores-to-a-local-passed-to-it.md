# cl 13: a callee compiled in the same file lets loads pass the stores into a local whose address it's given

Family: order

**Symptom:** a member-by-member copy into a local struct (`color.red = p->color.red; ...`) whose address is then passed
to a call. The original stores each byte before it loads the next (`mov al, [ecx+4]; mov [esp+14h], al; mov dl,
[ecx+5]; mov [esp+15h], dl ...`), yours loads ahead (`mov al, [ecx+4]; mov dl, [ecx+5]; mov [esp+14h], al ...`).
Member orders, pointers to either side, copy helpers, scopes, casts and initialiser lists all give your order.

**Cause:** when the callee is defined in the same source file, cl 13 compiles it first and learns that it doesn't let
the address escape, so the local isn't treated as aliased: the scheduler (logging cl's `sched node` lines) gives the
stores no edge to the later loads through other pointers, and each load is hoisted above the store before it (it's
ready earlier and outranks the store). With only a declaration of the callee, the local is escaped and every store has
an edge to each later load, which serialises the copy. Defining the callee below the caller changes nothing (it's still
compiled first), nor does taking its address elsewhere.

**Try:** if the callee may be in another file in the original, that's the natural fix. Otherwise a dead
`if (0) { extern void Escape(const T *); Escape(&local); }` next to the call (#2712's escape) gives the original's
order with no code; tag it. `CCustomCarEnvMapPipeline::CustomPipeRenderCB` (5d9900) matched this way (FAKEMATCH #3021),
where `sub_5da790` takes `&color`.
