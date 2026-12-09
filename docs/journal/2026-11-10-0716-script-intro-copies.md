# 2026-11-10: intro_text_line and intro_script_rectangle's constructors and destructors

**Done:** 4 inline copies on #57's list match, compiled from files that already emit them, with no source change:

- 463770: `??0intro_script_rectangle@@QAE@XZ`, from script.cpp
- 463750: `??0intro_text_line@@QAE@XZ`, from script.cpp
- 463780: `??1intro_script_rectangle@@QAE@XZ`, from script.cpp
- 463760: `??1intro_text_line@@QAE@XZ`, from script.cpp

**How they were found:** alias rows whose label is a function still in asm, for a symbol the same file's object
already defines (`llvm-nm --defined-only build/src/*.obj`), each then compared with `try-func.py`.

