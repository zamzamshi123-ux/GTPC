# 2026-11-14: AddWaterLevelTriangle and AddSayEvent, read with the block and allocator logs (solo48)

## Done

- **6e7d40 `CWaterLevel::AddWaterLevelTriangle`** (16, unchanged): the block log has branch 2's join copied into its
  then-arm (`copy L23588@1111 for jmp@1106 ... copied`). Branch 3's join gets no copy line at all, as it falls into
  the stores. In the original both of branch 3's arms move eax, and branch 1 cross-jumps into one of them. ThirdIndex
  in each arm gives the same code (the optimiser sinks it), and the line table has two statements per inner arm.
- **4e6550 `CAEPedSpeechAudioEntity::AddSayEvent`** (17, unchanged): only ebx and ebp are saved at entry; edi is
  already late. At `order regs` the first three returns go to the end. A constant temporary with no code takes ebx
  (`tv0 weight=1`). Taking one reference to 2 away doesn't move the saves.

## Next

The question in both is what makes the copy rule look at a join (6e7d40) and where cl puts a save (4e6550). Neither
is worked out in docs/decompiling.md yet (`over` and the save placement aren't).
