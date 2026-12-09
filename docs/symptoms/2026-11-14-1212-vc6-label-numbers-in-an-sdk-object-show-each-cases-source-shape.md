# VC6's label numbers in an SDK object show what each switch case holds in the source

Folded into docs/decompiling.md#compiler on 2026-11-15.

Family: tools

**Symptom:** a VC6 draft whose switch has the right cases but whose inline verdicts (or code) are off, and the source
text of each case is a guess. The RW SDK's objects keep their local symbols: a switch's case labels are `$L<n>`, and
VC6's front end numbers them in the order it reads the file, with every `if` (at least one), `do`/`while` (three) and
explicit cast (one, even `(int)` or `(RwBool)`) taking numbers of its own. A plain call with a variable for its
argument (`return f(value);`, `result = f(value); break;`, an implicit enum or `void *` conversion) takes none
besides the case's own label. A `default: break;` gets a late number, where a switch with no default has its exit
label numbered just ahead of the first case. The jump table's label is numbered by the back end, after every label of
the inline copies made while compiling the function.

**Try:** compare `$L` deltas between consecutive case labels in the SDK object with ours (llvm-objdump -t; the
labels sort by address in the section). In `_rwD3D9RWSetRenderState` (7fe420, rwcore.lib's d3d9rendst.obj) every case
was 1 apart and the alpha test case 4 (its three ifs), so the four fog cases were calls to statics (not inline code),
no case cast its argument, there was no `default`, and RENDERSTATESETCHANGED had no do/while. With those the inliner's
budget fitted and the function matched. Inline copies' labels come from the back end, so the delta from the exit
label to the jump table also counts every inline copy (a check on which callees were expanded). Measured with
a probe: a switch whose cases call distinct functions, one argument form per case.
