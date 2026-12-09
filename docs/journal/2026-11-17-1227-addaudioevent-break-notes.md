# 2026-11-17: AddAudioEvent's LOADING_TUNE_START `break;` (#2830, notes only)

**Done** (#2830):

- Tried to bring back Android's `break;` at the end of the LOADING_TUNE_START case in
  `CAEFrontendAudioEntity::AddAudioEvent` (4dd4a0) with no other invented change. Nothing matched, so the `return;`
  stays, tagged. The function's comment has a dated line listing what was tried.
- With `break;` every one of these is 0x19c2 bytes, plain `break;`'s code, with the zero in eax:
  - braces round the case's body;
  - `if (AreSounds...) break;` inside the outer if;
  - the three tests in one `&&`;
  - a `break;` closing the outer if;
  - no `break;` in the last case;
  - `default: break;`;
  - a `return;` after the switch;
  - a `return;` in the last case, or in TIMER_COUNT's inner test;
  - fEventVolume declared where it's set, or the RESPRAY factors declared in that case.
- Changes that do move the code are no closer:
  - CAESound declared first: 0x199a.
  - The volume computed before the vectors: 0x19c2, with the prologue's order changed.
  - The LOADING_TUNE_STOP case put before START: 0x18d2, against Android's case order.

**Learned:**

- The logging C2 (`order` lines of the `blocks` hook) shows the difference before colouring:
  - With `return;`, "order regs" ends `@728 @750 @752 @538 @755 @755` (54 blocks). The case's own exit block
    stays before the last case, and the switch's end (given TIMER_COUNT's break line) is a separate block from the
    return.
  - With `break;`, it ends `@728 @752 @750 @755` (52 blocks). The case's exits are the switch's end itself, laid out
    after the last case.
  - The il and final orders are the same in both. So the bytes depend only on how many blocks there are before
    colouring, and on where those blocks sit.
- None of the `break;` shapes add a block between the case and the switch's end. Any statement that would add one is
  code that Android doesn't have.
- On Windows, `tools/logging-cl.py` can't make its copy: `os.remove` fails on the read-only `C2.DLL` copied from
  `deps/`. Making the file writable (`os.chmod`), running `patch-c2.py`, then renaming `BIN.partial` to `BIN` works.
  From Git Bash, set `MSYS_NO_PATHCONV=1` so that `/d2Fg...` and `/I...` aren't rewritten as paths.

**Next:**

- Look for a cl 13 form that keeps the switch's end and the function's return as separate blocks without a
  `return;`, such as code after the switch that compiles to nothing but still makes a block. A small test with the
  logging C2's `blocks` lines would be quicker than this 6400-byte function.
- Fix logging-cl.py's `make_copy` to clear the read-only bit before `os.remove` (a separate change).
