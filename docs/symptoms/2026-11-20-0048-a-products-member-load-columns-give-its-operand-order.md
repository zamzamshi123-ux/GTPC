# A product's member-load columns give its operand order

Family: floats

**Symptom:** a commutative product of two members of one kind (`v1.z * normal.z`, two by-value parameters) compiles one
way round in cl 13 and the other way written the other way round: on a rank tie cl keeps the incoming order. Which way
the original wrote it looks undecidable, as both orders give clang the same code.

**Try:** read the row's columns. clang puts a member load at the member NAME's column and the `vmul` at the `*`, so in
libGTASA's row 341 of ProcSurfaceInfo_c::IsPtInTriangle2D (5a2f80) each product's first load sits one column before its
`vmul` and the second load four after it: `normal.x*v1.x`, normal first, tight. An r15c splice of
`\t\tfloat d = -(normal.x*v1.x + normal.y*v1.y + normal.z*v1.z);` with the next line `\t\t*z = (-normal.x*x -
normal.y*y - d) / normal.z;` gives rows 341-342 column for column (`v1.x*normal.x` doesn't), and under cl
`-(normal.x * v1.x + normal.y * v1.y + normal.z * v1.z)` matches where `-(v1.x * normal.x + ...)` was 2 bytes off and
`-DotProduct(v1, normal)` contradicted the DWARF (FAKEMATCH #3473's part removed).
