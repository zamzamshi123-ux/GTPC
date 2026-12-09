# Thousands of forms of a small function in one VC6 compile, compared by bytes

Folded into docs/decompiling.md#closing-a-near-miss on 2026-11-14.

Family: tools

**Symptom:** a RenderWare draft (VC6) is down to an operand order, a sum's order or the place of a few instructions, and
the form that decides it is one of thousands (which products are bracketed, which term comes first, how each row is
grouped). One `try-func.py --diff` per form takes about three seconds, so a search stops at a few hundred forms and
the earlier passes' notes say "no form found" from samples.

**Try:** put every form in one C file as a function of its own (`m000` ... `mfff`, after the source's includes and
whatever the function inlines), compile it once with the build's VC6 flags (`tools/logging-cl.py --vc6 /nologo /c /O2
/G5 /Ob2 /Gy /GX /MT` and the include paths), and compare each function's COFF section with the original's bytes, with
the four bytes at each relocation zeroed on both sides. 4096 forms of a 208-byte function take ten seconds; more than
about 4000 functions hit the object format's 32K section limit, so compile in chunks. `_rwMatrixIdentityError` (7f1590)
matched that way (the one bracketing of 4096), and `MatrixMultiply` (7f12f0) statement by statement: every form of one
statement (7 bracket shapes per product, 3 groupings, 6 term orders: 17836) with the others fixed, keeping the form
whose bytes agree with the original's furthest from the start. A function's code didn't depend on the others in the
file: both matches came out the same in their own source. The search says which form matches, not why: what it finds
is a FAKEMATCH unless the asm or the commute log gives the reason.

Also from this pass: executing the x87 instructions of both sides symbolically (a stack of expression strings; the
integer copies tracked through their stack slots) prints each stored value as the expression the code builds, in the
order it builds it, and a plain text diff of those says which sum or product is the other way round without reading
the listing.
