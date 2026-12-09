# A strength-reduced index against an array load turns on the array's pointer number, mod 4

Family: floats

**Symptom:** a loop over an array of structs addresses each element as `[index + array]` (`lea eax, [ebx + edx]`,
`fld [ebx + edx]`) where the original has `[array + index]`, the array being reloaded from its owner after a call. The
`commute` line ranks the strength-reduced index (`tv2068`, `1.0500`) above the load (`[tv1376+0]`, `1.0008`), and moving
the index's own number to a multiple of 1024 (the only way its rank gets under 8) would take 20 fewer nodes or 1004 more.

**Try:** move the LOAD's pointer instead. `[tvN+0]` ranks `(N mod 4) * 4000h + 8`, so one, two or three more late
temporaries ahead of the load's address temporary (a float bracket outside the loop, a named float used once) take it
to `4008h` or more, above any index under 1024 * 64 / 4000h. Check every other `commute` line the shift crosses: a
loop's own sums of two `[tvN+k]` reads flip by the same mod-4 rule, and straight-line temporaries later in the function
(an Offset sum's `[tvN+0]`) can need the total shift back at 0 mod 4, which a bracket placed between the two corrects.
In `CPedGeometryAnalyser::ComputeEntityBoundingBoxCornersUncached` (5f1fa0, #238) one bracket before the loops (+1 for
the array pointer) and three after them (back to +4 for the rest) did it, all four column-backed in libGTASA, and the
three after also moved the join block's scheduler region edge by the two nodes center's `lea` needed. The tvorigin kit
(`~/.cache/gtasa-pc/ida/tvorigin/kit`, `tvhook.py` and `tvlog.py`) shows which pass makes each temporary and where.
