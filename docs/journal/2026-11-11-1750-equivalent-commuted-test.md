# 2026-11-11: --equivalent takes a commuted test reg, reg in SecuROM-rewritten bytes

**Done:** `try-func.py`'s `same_operands`, which compares an instruction where SecuROM rewrote the bytes, now takes a
`test` of two registers with them either way round. Everything it didn't rewrite is still compared byte for byte, so the
allowance reaches only moved functions and the patched ranges of `config/rewritten.csv`, as the base/index swap does.

**Learned:** `CGangWars::TellGangMembersTo` (444530) differed only by `85 F8` (`test eax, edi`) where cl gives `85 C7`
(`test edi, eax`). In the asm, all 31 other `mov reg, imm; test reg, reg2` pairs have the constant's register first;
the one exception is this function, which SecuROM moved. Its source's VC10 side matches Steam's 447440 (`certain`), and
with the change `dual.py` says it's dual. To see what else the change touches, every draft in a rewritten function (97)
was compared as equivalent (rows set to `equivalent` in a throwaway copy, `try-func.py --all --flags /DNONMATCHING`),
before and after: only 444530's result changed. `dual.py --mapped` likewise changed only 444530 (175 dual to 176). Two
other drafts already passed as equivalent in that probe, before the change too: `CCarCtrl::GenerateOneEmergencyServicesCar`
(42b7d0) and `CCam::Process_DW_CamManCam` (51b120).

**Next:** record 444530 with `--dual` (its draft is claimed on #42 by another branch), and look at 42b7d0 and 51b120.
