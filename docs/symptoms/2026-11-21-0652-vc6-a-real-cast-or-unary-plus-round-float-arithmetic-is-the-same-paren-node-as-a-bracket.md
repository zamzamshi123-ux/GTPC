# VC6: a `(RwReal)` cast or a unary plus round float arithmetic is the same paren node as a bracket

Family: floats

**Symptom:** a VC6 (RenderWare) float sum needs brackets that change nothing in C (the skin blends, #2715 #2762
#2799), and a plainer stand-in is wanted. This is crL's cl 13 rule R2 (#3641) measured for VC6.

**Measured** (crQ, 2026-11-21, `commute` lines of `o->x = m->_11 * i->x + m->_12 * i->y + m->_13 * i->z` with the first
product respelled, then in Blend1Weight's context):

| first product | node | Blend1Weight, a bracket replaced |
|---|---|---|
| `(m->_11 * i->x)` | `(paren (mul ...))` 104.805a | (the tagged form) |
| `(RwReal)(m->_11 * i->x)` | paren, the same rank | 0 bytes off |
| `+(m->_11 * i->x)` | paren | 0 |
| `(RwReal)(double)(...)` | paren | not run |
| `RwReal t = m->_11 * i->x;` used once | paren | 33 off (renumbers) |
| `RwReal t; t = m->_11 * i->x;` used once | paren | not run |
| `__inline` taking the floats by value, or taking pointers | none (bare `mul`, 103.803e) | |
| brackets round the operands, `(m->_11) * (i->x)` | none | |
| bare | none (103.803e) | 41 off |

So C has no reference parameters for an inline, but otherwise VC6 behaves as cl 13 does: only a bracket, a cast of the
arithmetic, a unary plus or a single-use named float makes the node. The named float also moves the temporaries'
numbers, so in context it isn't the same as the bracket. A bracket round a leaf is dropped.

**Try:** none of these is plainer than the bracket. A cast or unary plus is as invented as the bracket, so swapping one
for the other is a trade, not progress. A named local is a real form only where the evidence shows it, and the D3D9
skin path has no rows or DWARF. Use the table to read a paren node in a VC6 `commute` line back to its possible
sources.
