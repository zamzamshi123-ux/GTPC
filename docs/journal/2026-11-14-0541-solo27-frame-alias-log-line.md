# 2026-11-14: solo27, a "frame alias" line in the logging compiler

**Done:** `tools/patch-c2.py` logs the EH alias that solo23 found by hand (docs/symptoms/2026-11-14-0515). Two new
hooks in the frame section (.c2frm):
- the call of the liveness walk (1075beca, `call 107778c7`) goes through a wrapper that empties a table of 32 entries,
  sets a flag while the walk runs, and when it returns prints a `frame alias` line for each entry;
- the walk's next instruction (10777a39, `mov edx, [esp+14h]; test byte ptr [edx+9], 1`, put back after the hook):
  for a call, as 10777fc5 takes them (class 0Fh, or op 1A2h), each kind 0Ch operand of either list whose alias
  symbol (`[op+18h]`, below `[108707a4]`) has `__$EHRec$` in its own list (`[108707c4][sym]`, compared by name) is
  counted in the table.

A line reads `frame alias <function>: sym=<n> calls=<calls with it>: [ group ] [ group ] var=id ...`, the base group
first, then the scope group, then the alias's own variables, each one that's in memory or in the frame's list, with
its `frame var` id (-1 for `__$EHRec$`, which has a place of its own). The lines come after `frame refs` and before
`frame`. `tools/frame-model.py` reads them: `show` prints each one (most calls first) and marks the variables of the
first with "EH alias".

```
C2LOG:	frame alias CWeapon::DoBulletImpact: sym=192 calls=50: [ ] [ _Temp$=27 ] __$EHRec$=-1
C2LOG:	frame alias CWeapon::DoBulletImpact: sym=178 calls=1: [ ] [ $T43423=36 $T43422=35 $T43421=38 $T43420=37 _Temp$=27 _event$39228=39 ] __$EHRec$=-1 _event$39228=39
```

The second kind is new: a call that has an alias of its own (an escaping local passed to it, here an event's
constructor) gets the EH symbol merged with that one, under another number, and the merged one has the group of the
block the call is in, not the head's. So a function has one EH alias on most calls and a few on one or two each.

**Checked:** 14 files logged with the old and the new patcher, `frame-model.py log --nonmatching` (AnimManager,
replay, roadblocks, Ropes, World, PedGroup, PedIntelligence, Population, StencilShadows, occlusion, TaskCar,
TaskPolice, train, Weapon): with the `frame alias` lines taken out, the logs are the same but for pointer values (7 or
more digits) that differ between two runs of the same copy, and the objects (timestamp and path aside) and listings
are the same. A compile without `/d2Fg` gives the stock compiler's object. VC6's patched `C2.DLL` hashes as before
(3a26956c...), as nothing of its build changed. The DoBulletImpact line above is solo23's debug log's set.

**Next:** run it over the drafts with exception handling (this session's Part 2).
