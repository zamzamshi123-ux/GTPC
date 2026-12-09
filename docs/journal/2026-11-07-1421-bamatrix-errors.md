# 2026-11-07: bamatrix.c's error functions

**Done:** `_rwMatrixNormalError` (`7f1500`, #361) matches, from Android's `bamatrix.cpp`. `MatrixMultiply` (`7f12f0`),
`_rwMatrixDeterminant` (`7f1450`), `_rwMatrixOrthogonalError` (`7f14a0`) and `_rwMatrixIdentityError` (`7f1590`) are
drafts. `MatrixMultiply` stays non-static, though the SDK has it `static`: the matching `_rwMatrixSetMultFn` and
`_rwMatrixOpen` refer to it, and as a `static` their references became `__local_` names that nothing defines.

**Learned:** all four drafts differ only in which operand of a multiply the x87 code loads first. In
`_rwMatrixDeterminant` the SDK's `RwV3dCrossProduct` gives the x term the original's order and the y and z terms the
other. Written out by hand with the y and z operands swapped, cl turns the x term round instead, whichever way it's
written. So cl seems to pick the order of a commutative multiply itself, and the source can't set it term by term.

**Next:** these four, if a way to steer the operand order turns up.
