# 2026-11-30: (mint) magic numbers: Bugstar (#4544, part of #4452)

## Done

- `Bugstar/BugstarInterface.h`: `BUGSTAR_FIELD_VALUE_LENGTH` (2048), `BUGSTAR_CONFIG_LINE_LENGTH` (100),
  `BUGSTAR_NUM_CONFIG_PARAMS` (4), `BUGSTAR_METHOD_LENGTH` (10) and `BUGSTAR_NAME_LENGTH` (64).
- `Bugstar/BugstarPC.h`: `BUGSTAR_PORT` (3490).
- All marked `// real name unknown`: Android's Bugstar has the same literals, and the DWARF's enums there are only the
  message and field ids.
- This waited for x6c's #4548, which changed BugstarInterface.cpp, to merge.

About 15 literals.

## Next

- Left: CreateBug's `SetPlatform(1)` and its 64-byte scratch string.
