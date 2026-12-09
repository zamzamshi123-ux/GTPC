# 2026-11-16: the last game functions still in asm, listed, and four PC-only ones matched (asm28)

**The list** (main at 89126b701): 117 game functions still count as not done in `report.py` (an asm file, no
`matching`/`dual` row, not an import or library slot, funclets left out).

| Kind | Count | Addresses |
|---|---|---|
| Drafts (`nonmatching`), another agent's | 20 | 42de80, 457410, 45d060, 4629e0, 4c4570, 4c8e60, 4caae0, 4dfe30, 527fa0, 575130, 5d9900, 5dad00, 5f1fa0, 60dc50, 629920, 63e990, 6513a0, 6d85f0, 6e1a60, 745920 |
| Bare `ret` / `ret N` stubs among a file's copies | 50 | streaming.cpp 406cd0 407140 407340 407350; pathfind 452f90; phones 453df0; script.cpp 4634f0 463530 4650e0; tag/stuntjump 49cc10; Camera.cpp 50e290-50e330 (11) and 50e390-50e3d0 (5); Game 53c530; Main 53d480 53d5d0 53d5e0; Pad 53fb40; Frontend 572d90 572e90; Radar 585fe0; hud 589260 58aa40; EmergencyPed 5de330; Ped 5e0190; PedFight 5f0050; PedIntelligence 5fec80; PlayerPed 609700 609f70 60b640; skeleton 6193e0; Heli 6c4640; StencilShadows 70f9a0; MemoryMgr 72f390 72f3a0; Weapon 73b290; WeaponEffects 742a80 |
| Constant returns and `mov eax, ecx` | 12 | 4633d0, 48e8d0, 4b8760, 4d38d0, 538b20, 541a60, 55f450, 59b890, 5ddb60, 5feba0, 6096f0, 70f990 |
| Member getters/setters of an unknown class (thiscall) | 17 | 492c80, 4d7880, 4d8380, 4d8390, 4d83b0, 4e7f60, 4e7f70, 509860, 509880, 509890, 5098e0, 52d1b0, 53fb60, 541320 (CPad's AverageWeapon / AverageEntries), 744dc0, 5b2ab0 (CColAccelItem-shaped constructor), 72f380 (not thiscall: returns `CreateSemaphoreA(0, 1, 1, 0)`) |
| A free helper of unknown name | 1 | 588800 (hud.cpp, `n >= 10 && n < 16`) |
| SinTabel/CosTabel in radians (fxEmitter.cpp) | 2 | 4a1340, 4a1360: decompiling.md's open row; sprite2d.cpp's table-unit form blocks them (wl10) |
| PC-only code (Windows, SecuROM-adjacent) | 7 | osw.cpp 7467d0, 746800, 747130, 747140, 747150; Entity.cpp's 5327c0, 5327d0 (jumps into CustomBuildingDNPipeline.cpp's PC-only code) |
| Static initialisers with no file | 7 | 84e110, 850dd0-850e70 (statinit's reading stands) |
| std:: | 1 | 5eccb0 (`vector`'s `_Xlen`/`_Buy`, left alone) |

None is a C runtime function (lib5's) or in config/rewritten.csv.

**Done:** four PC-only ones.

- 7467d0 `sub_7467D0`: sums the low 24 bits of each dword in a range. A plain `for` loop; cl 13 gives the original's
  alignment `nop` after `push esi` by itself.
- 746800 `sub_746800`: SecuROM's. Two `__asm` blocks store a label's own address into a local each, a third calls
  SecuROM's API through `GetCurrentThread` with magic values in eax/ecx while `unk_8d6214` (osw.cpp's `.data`, 32) is
  set, and the sum of the code between the labels goes into a dead local. With three 4-byte locals the sum took the
  lowest slot in all 12 orders of declaration and initialisation; the original's frame (start -0Ch, end -8, sum -4) has
  the two addresses as one 8-byte object, as cl lists slots by size, smallest first. A two-element array matches
  (FAKEMATCH #2869: array or struct isn't known). Its fill is `cc`, as the original's is.
- 5327c0, 5327d0: Entity.cpp's first two copies are bare `jmp`s to `nvc` and `sub_5d72c0`, so Entity.cpp called them
  through forwarding inlines with the same arguments. Written as two inlines in Entity.cpp used at the three call sites
  (CreateRwObject, PreRender); the callers compile the same, and the full build still matches (FAKEMATCH #2870: names,
  owner and header unknown; our object emits the copies late in its run where the original's are first).

**Left, with why:** the thiscall getters (Pad's 53fb60 `Phase == 11` and 541320 `AverageWeapon / AverageEntries`,
Camera's, ControllerConfig's, the audio ones) need a member declared in a shared header, which adds symbols to the
count-fragile units, and no name. 747130/747140/747150 read the bits of a WM_KEY lParam (extended flag, scan code,
context code cleared) through a type nobody names; writing them would invent both the type and the functions. The
bare `ret`s and constant returns have no evidence of whose they are (vtstubs, asm1, asm7).
