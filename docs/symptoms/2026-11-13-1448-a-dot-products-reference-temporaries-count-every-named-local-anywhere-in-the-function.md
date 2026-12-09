# One term of an inlined dot product turned round: count Android's named locals over the whole function, later ones too

Folded into docs/decompiling.md#operand-order on 2026-11-14.

Family: floats

**Symptom:** a draft is the original but for one `fld`/`fmul` pair, the x term of a `DotProduct` of two vectors read
through pointers (`fld fwd.x; fmul speed.x` for the original's `fld speed.x; fmul fwd.x`), and the `commute` lines give
DotProduct's two reference temporaries numbers a pool apart (`$T116607$1499` and `$T116608$1540`): the x term is ranked
by the pointers' numbers mod 8, the y and z terms by the whole numbers. No form of the statement moves the pair's
numbers apart from each other, and forms that fix it turn another dot product's x term. `CCam::Process_FollowCar_SA`
(5245b0), its last 4 bytes, after about a hundred forms of the statement and of the code ahead of it.

**Try:** measure the count first, with initialised dummy locals (`float fDummy0 = 0.0f;`, a probe only): the inliner's
temporaries behave as if numbered after all the function's own symbols: a named local *anywhere* in the function, after the
statement too, moves them by one, and the two temporaries of one call stay a fixed distance apart (41 here, 5 with
Android's argument order), so each count gives one pattern over all the function's dot products. Sweep 1 to 8 with the
draft's forms and again with Android's forms of the same statements (the argument order, `GetMatrix()` for `m_pMat->`):
here the draft's forms never matched (4 dummies got the FOV right and pushed two locals past the first pool of 31),
and Android's forms matched with exactly 3, at the top, in the middle or at the end of the function. Then look for
that many locals Android declares and the draft folded away, in the whole function: `float dA = gOldAlpha - Alpha;`
and `float dB = gOldBeta - Beta;` for the two tolerance tests (the draft had the differences inside `CMaths::Abs`), and
`bool bTopCast = false;`, set to true beside `gTopSphereCastTest` and read only by Android's own code, 400 lines after
the dot product. Two more things seen on the way: an inline getter whose value is an `int` (`GetVehicleType()`) leaves
one such symbol per call and one returning an `int16` (`GetModelIndex()`) leaves none; and a getter call whose result
is unused, or a bare declaration, leaves nothing, so neither works as a probe.
