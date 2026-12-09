# Strength-reduced pointer temporaries don't move for unused locals, unlike reference temporaries

Folded into docs/decompiling.md#operand-order on 2026-11-14.

Family: floats

**Symptom:** an x87 add of two members of the same array element (`m_aCheckPtArray[i].m_pointDir.z +=
m_aCheckPtArray[i].m_multiSize`) has its operands the other way round from the original, the `commute` line ranks them
as strength-reduced pointer temporaries (`[tv634$634+0]` against `[tv762$762+0]`, both 2 mod 4, a tie), and the fix of
docs/symptoms/2026-11-13-1448-* and -1609-* (count the whole function's named locals, probe with initialised dummies)
doesn't move them. `CCheckpoints::Update` (7229c0, FAKEMATCH #2038): 0 to 8 unused `int zzN = N;` locals at the end, and 1
to 8 unused `float zfN = playerPos.z;` locals at the top or at the end, all leave the same 4 bytes and the same `tv`
numbers.

**Try:** tell the two kinds of temporary apart in the `commute` line before probing: a `$T<n>` (an inline's reference
temporary) follows the named-local count, a `tv<n>` (a loop's strength-reduced address) does not. The five locals that do
match there (`distSq` and `sizeSq` in two blocks, `minZ`) all take part in the code, and they add 6 ahead of `tv634` and
8 ahead of the others; `minZ` alone gives 6 bytes with x's add turned too. So for a `tv` order look for a statement-level
difference (an expression split or joined, a value tested through a local), not for a declaration Android has and the
draft dropped.
