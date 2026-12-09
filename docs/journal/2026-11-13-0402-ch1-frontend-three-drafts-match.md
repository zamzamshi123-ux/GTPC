# 2026-11-13: ch1, three of Frontend.cpp's four drafts match (#181)

**Done**
- `CMenuManager::ProcessFileActions` (578d60, 496 bytes) matches. The save case's `if (fid > 0)` arm assigns
  `found_pack = true;` again (FAKEMATCH #2113: Android's has no such line, and it changes nothing at run time).
- `CMenuManager::DrawBackground` (57b750, 2880 bytes) matches. Its second `switch` has one case per background, in the
  enum's order (2 3 4 5 6 7 8), each with its own rectangle, where the draft grouped the cases that end up sharing
  code; and the three map values saved round `PrintMap` are declared scale, x, y (the members' order, and the order
  they're restored in).
- `CMenuManager::AdditionalOptionInput` (5773d0, 6544 bytes) matches. The space-bar menu's two loops over the five
  blip texts are written out as five `if`/`else` pairs each.
- `CMenuManager::PrintMap` (575130) is still a draft, unchanged in code, with what the logs show added to its comment.
  `sub_574330` (`mov eax, ecx; ret`, nothing refers to it) stays in asm: nothing says whose constructor it is.

**Learned**
- A byte constant only gets a temporary once a second use is dominated by a first, and the references are counted after
  the optimiser has removed dead code. Two copies of `true` into `found_pack` with calls between them put the temporary,
  and so `found_pack`, in `ebx`, the only register a byte can have across a call, for the whole function: that's the
  original's `push ebx` at entry and its `mov bl, 1` ahead of the load case's two stores. With one copy SaveSucessFull
  (priority 16 against 2) took `bl`. `== true` and `>= 1` tests give the constant `ebx` too but keep their `cmp`.
  (docs/symptoms/2026-11-13-0337-*)
- The registers cl copies a float through (`mov ecx, [esp+10h]; mov [esp+38h], ecx`) aren't the allocator's: they're
  handed out in turn as the code is written, and the turn carries from block to block in source order. Five identical
  rectangles therefore come out in three forms, and which blocks cross-jumping can merge says how many separate bodies
  the source had and in what order. A dozen compiles gave each form's effect on the turn, and a ten-line enumeration
  then showed that no order of five groups fits and that seven bodies in the enum's order do.
  (docs/symptoms/2026-11-13-0350-*)
- A constant-count loop that cl unrolls completely leaves the same bytes as the statements written out, but not the
  same function for the optimiser: `AdditionalOptionInput`'s swapped `fld`/`fadd` pair, two thousand lines earlier,
  followed it. The earlier notes (a function-wide count, "less code gives the original's order") were this.
  (docs/symptoms/2026-11-13-0356-*)
- Declaration order decided two stack slots and a load order in `DrawBackground` (four bytes), as #2112 found elsewhere.

**Decided**
- The repeated `found_pack = true;` is tagged, though the binary needs some second reference there: the line itself is a
  guess at its form.
- Seven cases and the written-out texts aren't tagged: the listing has no loop and no sign of grouped cases, and
  nothing in Android's source covers either block (both are PC only).

**Next**
- `PrintMap`: the last two products of the section loop's `CRect` (index * stretch for stretch * index) and the legend
  block's two slots (y_position in max_e's, halfy in max_w's in the original). Worth looking in it for the same kinds of
  thing: statements the draft groups or loops over that the original wrote out, and its locals' declaration order.
