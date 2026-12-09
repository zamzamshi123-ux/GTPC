# 2026-11-14: what keeps the last address-taken local live in an EH function, and DoBulletImpact (solo23)

**Done**
- I read C2.DLL's liveness walk (107778c7) and logged it with a debug copy of the frame hooks (scratch only, not
  committed). For each instruction it logged the three sets and every kind 0Ch/6 operand's alias list. At every call,
  the walk takes as used the locals of the call's alias operands (10777fc5, 10778108). In a function with exception
  handling, every call has one operand whose alias is the base group, one scope's address-taken locals and
  `__$EHRec$`. That alias is made once the IL has been read (1073b8ca, 107b8851, 1073a480) from the head of the list
  of scope groups (108707a8). That's the group made last (1073be78, at a scope's start with an address-taken symbol),
  not the function's own. Small tests pinned down which blocks make a group and which locals the alias keeps (new
  symptom file).
- `CWeapon::DoBulletImpact` (73b550) matches. The second vBulletPath's block was the last group. Android's
  `CVector VecTarget;` in the `else` (DWARF: no location) makes none, as its constructor is empty.
  `CVector VecTarget(0.0f, 0.0f, 0.0f);` makes that block the last group, and VecTarget never escapes, so the alias
  keeps only Temp. The frame is the original's 0x6c and the diff went from 2410 bytes to 10. The rest was brackets
  round both angle-of-incidence products, which put the `fmul` ahead of the argument's `push ecx` as in
  docs/symptoms/2026-11-11-1636 (FAKEMATCH #1766), and the shotgun cases ahead of the Desert Eagle's in the
  `fShootForce` switch, which the original's case bodies' order says. It's in config/rewritten.csv, but
  `tools/dual.py` says not dual, and the compact exe's bytes match cl 13's, so it's a plain accept.
- I scanned the 15 free game drafts with EH funclets (no RenderWare, none of Automobile, Camera, carai, the audio
  entities or the script handlers) with the debug log: each one's EH alias, and its frame against the original's.
  Only the two StencilShadows drafts (sub_70fae0, someShittyCrash_afterCarBlownUp, 12 bytes bigger) have a frame
  bigger than the original's with locals in the alias that cost it. They're Sprite.cpp's chunk (#300, zyqvolt's), so I
  left them. AddToPopulation and ScanForCollisionEvents are smaller than the original, and the rest have the original's size.

**Decided**
- VecTarget's arguments are a guess: FAKEMATCH #2403. The bytes say it was built by an inline constructor that writes
  its members (or bound to a reference), and Android's DWARF says it's the only local there, but nothing says with what.
- The debug hook stays out of tools/patch-c2.py for now (solo22 is working on it): it's a few hundred bytes in the frame
  section, hooking 10777a39, and could become a "frame alias" log line later.

**Next**
- StencilShadows' two drafts, for whoever has #300: their vecOrigin, vecTip and invMatrix are at function scope and
  escape, so they're in the alias whatever block comes last. Their blocks are the place to look.
