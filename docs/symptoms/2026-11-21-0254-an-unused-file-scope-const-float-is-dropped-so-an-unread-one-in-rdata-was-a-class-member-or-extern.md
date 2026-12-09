# An unused file-scope const float is dropped, so an unread one in .rdata was a class member or extern

Family: data

**Symptom:** DamageMgr.cpp's `.rdata` in the original has 220.0f at 871644, after `DAMAGE_THESHOLD`, and nothing
reads it. Android defines it as `static const float DAMAGE_ENGINE_THRESHOLD = 220.0f;` (DamageMgr.cpp:8). Defined that
way, cl 13 emits nothing for it: the placed section stays 0x10 bytes and the exe has 0 there.

**Try:** a form that keeps one: a class's static const member defined in the file (TaskCarUtils.cpp's three unread
`CCarEnterExit` constants, 86f0f8-86f104, are emitted) and an `extern const` (DamageMgr.cpp's `DAMAGE_THESHOLD`,
declared `extern` first). An unread scalar const in a file's `.rdata` therefore wasn't a plain file-scope `const` or
`static const` in the original's text, whatever Android says, unless something took its address. Not
tested: whether a file-scope const that some code reads by value is kept once cl has folded every read.
