# A column's depth is settled by a neighbouring call, and a load's line by where the global is read

Family: tools

**Symptom:** a tagged form, such as a bracket round a lone member or a local's initialiser, where libGTASA's columns
fit two readings. For example, the bare form one tab deeper (`if(` against `if (`) fits as well as a bracketed form
at the shallower depth. Or a line-diff `=split` puts one original line's code on two of ours, Android's text included.

**Try:**

- **Settle the depth from a neighbour of fixed shape in the same block.** A call's row is at the callee's name, so the
  call fixes the depth. In `CRadar::DrawEntityBlip` (587000), 1325's DrawRotatingRadarSprite is at column 10, which
  is depth 9. 1324's test at 14 then fits `if (`. So 1323's index at 38 and member at 57 are one past r15c's bare form
  (37 and 56). The bracket the tag stood for, `float dir = (airstrip_table[airstrip_location].dir);`, is the
  original's (#2331). A space there would compile as the bare form.
- **A global's load row says which line reads it.** r15c merges two loads of a global and keeps the first one's line.
  If the original's load row is on the use line, the original reads the global there, not in an earlier local's
  initialiser. In `CPopulation::AddToPopulation` (614720), the PlayerInFocus load is at 1227:42, pPlayer's index.
  Android's `Int32 PlayerForGeneration = CWorld::PlayerInFocus;` with `[PlayerForGeneration]` puts it on 1223. So the
  original indexes with `CWorld::PlayerInFocus`, and PlayerForGeneration (no location) is declared bare (#2529).
- **List the DWARF's own locals that our text lacks** (fm6's missing_locals.py) and restore them. In nine tagged
  functions they gave the same bytes. They took no tag away, but they are the original's declarations, and
  `ClipRadarPoly`'s block `temp` replaced two invented floats.
