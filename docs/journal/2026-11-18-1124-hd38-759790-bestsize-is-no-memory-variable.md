# 2026-11-18: hd38, 759790: bestSize is no memory variable (notes only)

**Done:** `_TriStripStripTris` (759790, #346) is still a draft at 88 / 36. I checked hd37's lead on the exe: that the
pass top's zero weighs because bestSize is a memory variable in the original's IL, from an address taken or a field.
I tracked bestSize's slot through the whole function, then tried the forms that would take its address without code.

**Learned:**
- The exe never takes bestSize's address. Its slot ([esp + 24h], local +14h) has five direct references: the pass
  top's store and the two compare-and-store pairs. The only frame addresses are &edgelist, &meshOpFreeLists,
  &binListArray (pushed to TriStripBinEntryArrayCreate, TriStripMarkTriUsed and both TriStripFollow calls) and
  &binListArray[i], cached in a slot. The calls push this draft's arguments, all scalars by value. No aggregate is
  next to bestSize's slot, so it isn't a field.
- A static helper given &bestSize is inlined, and VC6 then scalar-replaces bestSize: same IL, same bytes. So do
  `(void)&bestSize;`, a pointer in a block, a one-field struct and 8 to 100 unused locals (symptom 2026-11-18-1027,
  extended).

**Decided:** notes only. Nothing natural makes bestSize memory, so this lead is closed.

**Next:** the zero's weight at the pass top has to come from something other than bestSize, and the exe has no other
store of the zero there. That points back at the split and the region growth (hd35's hooks), not at a missing
reference.
