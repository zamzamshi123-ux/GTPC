# inlflag: what sets the inliner's caller flag 0x40000000

#2566 left one term of cl 13's inline bonus unread: bit 0x40000000 at +84h of the caller's record adds
cost * w / 65534 to the argument bonus. This run found what sets it and checked the term.

- The only writer is C2 107b863e. 107686ba calls it before the inliner, only for a function whose symbol carries bit
  0x400000, and it sets the flag when the module's list of globals that are candidates for static initialisation
  holds one this function initialises. That function is the object's dynamic initialiser `$E<n>`. The flag then
  routes the finished function through 107b8477, which turns its constant stores into `.data` (t4: `P gp(1, 2);`
  leaves no `$E`).
- Checked by printing the caller record's +84h in a private copy of the logging C2 (the verdict hook's flags64 slot):
  0x40000001 in every `$E`, 0x1 or 0x20001 in every ordinary function. None of try/catch, SEH, destructors, setjmp,
  alloca, __asm, a local static, an escaped local or a site inside a handler sets it.
- `w` is the callee record's word +48h, which `inl_build_record` (1072edf0) scales from a count made by 1071b759. The
  count needs the store's base to be the first parameter as a memory operand, and it was 0 for every callee shape tried
  (18 sites). The bonus formula was checked by forcing the count: 15 initialiser sites dropped by exactly
  floor(cost78 * w / 65534). The divisor is 65534 (the magic multiply 0x20005).
- 606ba0 (#55): its caller is a member function, so the flag can't be set there. The constructor's verdict split can't
  come from the caller side, and the draft stays at 39 with #2566's notes. The other drafts whose comments blame an
  inline verdict (463c50, 406df0, 407180, 5f7540, 712f50, 582780) are ordinary functions too, so the rule changes none
  of them.
- IDA copy with names: ~/.cache/gtasa-pc/ida/inlflag/C2.DLL.i64 (`inl_mark_static_init_fn`,
  `static_init_convert_stores`, `inl_build_record`, `inl_record_walk`). Scratch tests and the patched logging C2s:
  build/inlflag/ in the worktree (not committed).
