# With exception handling, the last address-taken local is live with the others

Superseded by 2026-11-14-0515-* and 2026-11-14-0602-*; the corrected rule was folded into docs/decompiling.md#exception-handlings-aliases on 2026-11-14.

Family: locals

**Symptom:** the function has a local with a destructor, so it has an exception-handling frame. A vector or other
address-taken local declared late in the source (one whose address is passed to a call, `v.Normalise()` for one) gets a
slot of its own. The original shares that slot with locals of other blocks. The frame comes out bigger, and if the
first packing reaches 112 bytes, every local leaves the arguments' slots
(`*a-frame-of-112-bytes-has-no-local-in-an-arguments-slot*`). In the frame log (`frame-model.py show`), that local's
`live:` lists only itself, but nearly every other variable's `live:` lists it.

**Try:** read which variable every other one lists. Small tests (cl 13, `/O2 /GX`, `struct V { float x, y, z; void N(); };`,
`struct E { E(int); ~E(); int x[8]; };`) show that once the function has an `E`, anywhere in it, the address-taken local
declared last is the one marked like that:
- `if (a) { V t = *p; t.N(); } else { if (b) { V w = *q; w.N(); } if (c) { V u = *p; u.N(); } }` with no `E`: t, w and u
  share one slot.
- With `if (b) { E e(a); use(e); }` before the `if`, between w and u, or inside either branch: u is live with the others
  and gets a slot of its own.
- With the `E` after the `if`: `e` is the one marked, and t, w and u share again.
- A later `V z;` that's never used, or whose address goes only to an inline function that does nothing, changes nothing.
  A later local whose address really is passed does take the mark. In DoBulletImpact below, `CVector VecTarget =
  *pShotTarget;` passed to `AddTrace` in the last `else` took it, and both vBulletPaths then shared a slot.
- The local of a function inlined earlier on (`inline void inl(V *p) { V s = *p; s.N(); }`) doesn't take the mark. It
  goes by the source's own declarations, not by symbol number.

`CWeapon::DoBulletImpact` (73b550, a draft) is this. The second `vBulletPath` (the one after the `switch`) is
declared last and marked. That makes six 12-byte slots and a 120-byte first packing, which is then packed again
without the arguments' slots, for a 0x7c frame against the original's 0x6c. With that `Normalise()` taken out (an
experiment only), the frame is the original's 0x6c, with every slot at the original's offset: this, pWeaponInfo,
pPlayerPed with vec2DPedDist, Temp, both vBulletPaths with two temporaries, vecTarget, the vehicle case's two `ApplyForce`
temporaries, and the event. The diff goes from 2410 bytes to 271. Which source form leaves the original's last
address-taken local without a slot of its own is still to be found.

Found (solo23): it goes by the last block with an address-taken local, not the last declaration, and a later block
whose local doesn't escape frees it
(docs/symptoms/2026-11-14-0515-with-exception-handling-the-last-block-with-an-address-taken-local-decides-what-every-call-keeps-live.md).
