# A call's operand rank is its callee's declaration serial, so two calls to one function move together

Family: order

**Symptom:** a commutative operation whose operands each read a call's result, such as `CPickup::Update`'s
(457410, FAKEMATCH #3091) `(FindPlayerCoors().x - GetCoorsX()) * (FindPlayerCoors().x - GetCoorsX())`, comes out with
the factors the other way round, and you wonder whether the original's declarations could have turned them. crZ
(2026-11-22) measured it with the logging compiler. N `extern int` lines just ahead of `FindPlayerCoors`'s
declaration in player.h raised the call operand's rank, `(op654 label (...) ?12) 806.4059`, by exactly N (`.405a`
for 1, `.4099` for 64). Each factor's rank went up by the same N (`809.2ca3`/`809.2c61` to `809.2ca4`/`809.2c62`).
A pad between the declaration and the function (ahead of `CPickup::Update`) moved the `$T` serials by 2 and the
ranks by nothing. So the low word of a call's rank is its callee's front-end serial, as #973's flat sums showed for
different callees, and it is still in a product of computed operands that contain the call. Two calls to the same
function move alike, so their order can flip only where one factor's 16-bit hash wraps and the other's doesn't. For
#3091 that is a shift of 54109 to 54174 (mod 65536), as if `FindPlayerCoors` were declared about 11400 declarations
earlier. A 54140-line probe there flips the first sort (`809.001e` against `809.ffdc`, the left call first, as in the
original). The late temporaries' gap (`[tv1412]` against `[tv1419]`, 7) doesn't move, so the slots are still
swapped, 4 bytes off. No getter form changes that gap: `GetCoorsX`'s body bracketed, named, `* 0.125f`, cast or
bracketed cast. A bracket round the getter's return leaves no node at all, as its result goes through a `$T`.

**Try:** when two calls in one expression rank the wrong way round, a declaration ahead of the callee moves both
alike: it is a lever only for calls to different functions (#973's Green before Red) or for a 16-bit wrap, which
needs thousands of declarations, more than any real header difference gives. Measure the two factors' hashes with
the logging compiler before trying a header order. Kit: `~/.cache/gtasa-pc/research/crZ/` (`spec/fpc.py`, `spec/fpc2.py`, `logs/fpc*`).
