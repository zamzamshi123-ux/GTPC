# 2026-11-14: solo47, line-diff.py's overloads and access checks (#2431)

**Done**
- Overloads: line-diff.py picked a definition by its parameter count alone, and of several with the same count our last
  and Android's first. Both of `CSkidmarks::RegisterOne`'s overloads take seven, so our eSkidmarkType one replaced
  Android's bool * one and clang reported a redefinition. Each definition now keeps its parameters' tokens
  (`find_definitions(..., params=True)`), and of those with the count, the ones whose types fit llvm-undname's reading
  of the decorated name best are kept (`pick_definition`, `by_signature`): the same `*`s and `&`s, the same class,
  struct, union or enum name, and for a built-in type the same words where the text has any (a typedef such as UInt32
  fits anything). line-diff-fixup.py uses the same pick.
- Access: `-fno-access-control` on every compile, so our text can read a member Android's class makes private or
  protected.

**Checked**
- 720930 and 720ec0 compile and are compared with their own Android overloads (720ec0 with plain line-diff.py, 0 hunks;
  720930 through line-diff-fixup.py, for CReplay). 554b10, 610770 and 6ae0d0 now compile through line-diff-fixup.py;
  587000 gets past its private member and stops on its PC signature, one of the five known.
- Over all 16,871 game functions in config/matched, the old and new picks (our definition, Android's) agree on 16,736.
  The 135 that differ are all overloads with one count, and the new pick is the right one in each I read (the eDoors
  against uint32 `GetDooorAngleOpenRatio`s, `LoadTxd`'s name against its stream, `GetDistanceSquaredFromCamera`'s frame
  against its vector, and the RegisterOne pair): before, both members of each pair compared the same definition.
- 15 functions from solo40's and solo43's runs (13 that compiled, 2 that didn't), old against new line-diff.py: every
  field of the JSON the same. Five of solo43's 55 through line-diff-fixup.py: the same as its run.

**Next**
- The other overloaded functions' earlier results (the 135) were of the wrong definition; a fresh `--drafts --fakematch`
  run gives theirs.
