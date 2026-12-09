# A loop's operand tie between two late temps counts the late temps created between them

Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.

Family: floats

**Symptom:** inside a loop, one product's operands are both read through C2 late temporaries, the loop's walking
pointer (`[tv431+0]`) and a loop-invariant address CSE'd from an earlier statement (`[tv267+0]`, `pos + 4`). Both
rank `(n mod 4) * 4000h + 8`, so they tie and keep source order. In 5f3880 LiesInsideBoundingBox and 5f3970
IsEntityBlockingTarget (#454) both gaps are 164 (0 mod 4), and the original loads `pos.y` first. The kind-15 late temps
come out in one contiguous run of pools (256, 288, ... in 5f3880), so the gap is just how many late temps are made
between the two. Measured shifts of the loop pointer: one float bracket between them +1; one bracket in the loop body
+5; brackets round the loop's inlined `DotProduct(...)` call +3; one extra float-returning inline level
(`CMaths::Abs` returning `fabs(f)`, which is `{return (fabsf(_X));}` in VC7's math.h, instead of `fabsf(f)`, and
`sqrt`/`sqrtf` the same way) -1; removing a float bracket -1. These change nothing: code in the dead arm of a
front-end-folded `if (!ms_bUseEntityBoundsCaching)`, a `return;`, `int i;` declared outside the `for`, `++i`, int
literals in compares, unused locals, and draft callee bodies made visible with `/DNONMATCHING`.

**Try:** work out how far the pointer has to move (here 5f3880 needs any value other than 0 mod 4, and 5f3970 needs 2
or 3 mod 4, so one bracket outside the loop fixes 5f3880 but not 5f3970). Then look only between the statement that
first reads the invariant address and the loop: brackets or inline levels before that statement move both temps. A
header form that moves the right amount still has to suit every user: CBoundingBox::GetBoundRadius returning
`(m_sphereBound.m_fRadius)` fixes 5f3880 but flips about 100 matched functions, and the DWARF rules out the
`sqrt`/`fabs` overloads (libGTASA records inlined libc++ `_Z4sqrtf`/`_Z4fabsf` elsewhere, but none inside
CMaths::Sqrt or CMaths::Abs).
