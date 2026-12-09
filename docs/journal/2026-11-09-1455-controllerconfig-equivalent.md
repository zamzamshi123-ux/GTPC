# 2026-11-09: Two CControllerConfigManager drafts as equivalent (#147)

**Done:** `SetMouseButtonAssociatedWithAction` (52f590) and `ReinitControls` (531f20) are recorded with `--equivalent`.
The crack patched both (a `jmp` inside each), and what differs lies in those bytes: a swapped base and index in
`[ecx + eax + 0xb70]`, and seven nops of loop padding. Source unchanged but for leaving `NONMATCHING`.

**Learned:** `--equivalent` works on functions config/rewritten.csv lists as `patched`, not only `moved`, when the
difference falls in the patched range.

**Left:** `GetControllerSettingTextKeyBoard` (a real frame difference), as before.
