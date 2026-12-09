# Two test rows at one column on consecutive lines, with the ret at the closing brace, are returning `if`s

Family: flow

**Symptom:** libGTASA's rows put a function's two tests on consecutive lines at the same column (CEntity::
DoesNotCollideWithFlyers, 532d40: 995:7 for the tree test, 996:7 for the select of the flag), and the `bx lr` on the
closing brace 11 lines down. A single `return A || B;` or `return A ? true : (bool)B;` puts the ret on the return's
own line under r15c, and `if (A || B) return true; return false;` is other code under both compilers.

**Try:** `if (A) return true; if (B) return true; return false;`. Measured with the splice test (r15c, Android's
Entity.cpp, crD's sp/ef.py, ef2.py): it gives libGTASA's 60 bytes and DWARF, with the two tests on two lines at one
column and the ret on the brace. In tab-indented one-line form, the columns are 6 and the brace row is where libGTASA's
is relative to them. The sister HasPreRenderEffects' `if (` sits at 945:7, the same column as the two tests here. cl
13 gives the original's bytes for this form, for `if (A) return true; return B;` and for our old ternary: it turns `if
(flags & 0x400) return true; return false;` into `shr eax, 0xa; and al, 1`, just as it converts the uint32 getter to
bool. Only the rows can choose among them (#3437).
