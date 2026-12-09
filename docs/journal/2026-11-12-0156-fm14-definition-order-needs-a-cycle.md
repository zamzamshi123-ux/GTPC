# fm14: the definition-order lever only works inside a call cycle

## Done

- Nothing closed. Docs only: what limits fm13's definition-order lever, and notes on the issues it was tried on.

## Learned

- docs/symptoms/2026-11-12-0146: cl compiles a callee before its caller whatever the order in the file, so a callee
  defined further down is still scored by its compiled cost. Only inside a call cycle is one of them scored uncompiled
  (`cost78=0`), and the definition order picks which. A three-function test shows both in one file; #1685's pair call
  each other, which is why moving the definition worked there. docs/symptoms/2026-11-12-0102 now points at it.

## Tried, not closed (comments on each issue)

- #702 (`COctTree::empty`): a cycle (empty -> RemoveChildren -> delete -> ~COctTree -> empty), scored `cost78=0 go=1`,
  but cl still calls RemoveChildren, in five definition orders.
- #837 (`D3D9RenderPreLit`): no cycle, so NotLit keeps `cost78=82` (weighted 77 against inlT 74) defined on either
  side; five NotLit body forms and `inline` give the same cost.
- #765 (`CWeather::Update`): four body forms of `sub_72A460` and `IsExtraSunny` with Android's un-negated if/else, all
  31 bytes off at +5cd. The Foggyness block's direct `||` gets the original's layout where a single compare doesn't.
- Retried on current main, after #1886's Camera.h change, all as before: #1590 (2 bytes), #1640 (4), #1153 (4), #1092
  (8), #1713 (8), #1878 (15), and #1763, #1776 and #1782 (still differ).
- #1525 (zyqvolt's, not touched): `sub_710ba0` is a search that doesn't call back into ListEntities, so the lever doesn't
  fit it, which matches the issue's own note that both orders inline it.

## Next

- #837: no plain call of NotLit from PreLit inlines under cl 13, so the original's PreLit probably had the draw block
  written out (or a macro); the call site's weight is what to look at if not.
