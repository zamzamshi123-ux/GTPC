# 2026-11-16: DoVehicleLights' lea is a dropped lightFxId1 (x6e)

**Done**: `CVehicle::DoVehicleLights` (6e1a60) is still a draft (74 masked, 1585 bytes). The draft's comment gets the exact
requirement and a correction. DoHeadLightEffect (6e0a50) still matches. Only comments and docs change.

**Learned**:
- libGTASA's DWARF declares lightFxId1 and lightFxId2 at function scope, outside the colour locals' lexical block. The
  standalone 6e0a50 also works lightFxId1 out early. So declaring lightFxId1 in its block is invented, and it breaks 6e0a50.
  The location lists back no new form. lightFxId1 is in r0 from `lightFxId2 + 4` to the call (clang sank it), and dotProd
  is in d8 for the whole function.
- The earlier notes said a dropped range gets a stack slot, so the original's `lea eax, [esi + 7]` meant lightFxId1 had
  no range. That's wrong for `this + k`. Ours already drops lightFxId2, and its piece redoes the `lea` at the call
  (symptom 2026-11-16-0530). So the original dropped lightFxId1.
- What's needed: lightFxId1 (prio 12, free ebx ebp) must lose both registers before its turn. dotProd's integer range has
  to take ebx and the type's `$T` has to take ebp. In ours the type is at prio 10. dotProd's range is dropped when colG
  takes ebp, because it has already lost ebx, and the log doesn't show why. Volatile bools didn't change that.
- Removing lightFxId1 (a probe) drops the type to prio 8. TheCamera's global range then wins ebp on order (870 > 803),
  and 449's piece takes it next (84 masked).

**Next**: find what removes ebx from dotProd's integer range, and from the byte ranges dropped in the same batch, before
colG's pick. That needs a hook at the pick that prints each neighbour's free set (10722f3d is taken by the dropped-line
hook). Scripts: `~/.cache/gtasa-pc/helpers/x6e/`. rv.py scores 6e1a60 and 6e0a50 per variant, and lc.sh/col2.py give the
colour log. The hk.py/xp.py visit hook only prints the class mask (1d0) at insertion.
