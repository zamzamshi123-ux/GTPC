# 2026-11-14: solo34, `CColStore::SetCollisionRequired` (4104e0) is dual

**Done**
- 4104e0 goes from `equivalent` to `dual`: cl 13 still equivalent (the crack's `[esp + 0]` displacement), and VC10 gives
  Steam's 41b250 exactly, with its store of entityAreaCode ahead of the test, its threaded no-player path and its one
  shared call. config/dual-patch.csv and config/gta_sa_patched.sha256 regenerated through `try-func.py --dual`
  (185 dual functions, sha256 55d72aed25c2bce4...); `make-patch.py --apply` to a scratch exe gives that sha256.
- The form: each branch sets `entityAreaCode` itself (`else entityAreaCode = areaCode;` for the given area) and the test
  reads `entityAreaCode`. It's from libGTASA's line table (`tools/lines.py --cols`), not tried for VC10: line 344's
  FindPlayerPed call is at column 25, which is `CPlayerPed *pPlayer = ` after two tabs, so the original is tab-indented;
  lines 346 and 348 (the two area code assignments) start their right-hand side at column 21, which after three tabs is
  `entityAreaCode = ` (with `areaCode = ` it would be 15); and line 355's `CGame::currArea` load is at column 30, after
  `\tif(entityAreaCode == CGame::`. Not a FAKEMATCH. Android's source assigns `areaCode` and stores once, which is
  where it differs.

**Learned:** solo32 had tried the test on entityAreaCode with the single store; with the stores in the branches as well,
VC10 gives Steam's bytes (I didn't measure which half does it). The DWARF's columns, read against the original's tab indent, can say which
variable a line assigns.

**Next:** nothing on 4104e0.
