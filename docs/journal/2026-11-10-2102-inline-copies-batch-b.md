# 2026-11-10: second batch

**Done:** 407260, 4072a0, 407400, 62eb80, 4212c0, 645630, 691720 and 6c4130, header inlines that compiled files emit, from those files. All but 407400 (labelled `IsCheatActive` already) are where compiled code's calls to that name already go (`config/aliases/`), which is what ties a `sub_` or `dummy_` label to the name.
