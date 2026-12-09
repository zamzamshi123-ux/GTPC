# One 16-byte copy out of place shifted 155 Camera functions by 0x10, so rank a misplaced copy by the span it shifts, not its size

Family: tools

**Symptom:** `link7.py --compare` has a long run of an object's functions just off their addresses, all by the same
small amount, though each one's bytes and order are right. On main 6efad14b7, Camera.obj's copies of CHeliCamSettings's
in-class destructor and constructor (16 bytes each) sat at 509a20 and 50e490, where the original has them at 50e080 and
5173f0. Each pushed what followed it by 0x10 until the next copy that was out of place. So 155 of Camera.obj's
functions, in two runs (509a30..50e07f and 50e4a0..5173ef, aud132's ranges), sat exactly +0x10 off their addresses. The
class was at the top of Camera.cpp, where #3774's ord2b order put it.

**Try:** cam2's #4329 moved `class CHeliCamSettings` to libGTASA's place, Camera.cpp:17533, right after
Finalise_DW_CineyCams (:17464) and ahead of RandomiseABit (:17582), with nothing defined between (now
src/Game/Core/Camera.cpp:7320, after Finalise_DW_CineyCams at :7258). Android's Camera.cpp has the class at the same
place (:13269), and has had it since #1149, before PC's #1176. The destructor's copy then comes out in the first pass at
50e080, ahead of RandomiseABit, and the constructor, which calls SetDefault, waits to the second pass's end at 5173f0
(the original's `call 50e180; mov eax, ecx; ret`). aud132's audit (#3750
[7241403837](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7241403837)):

| measure, main 6efad14b7 → #4329 | before | after |
|-|-|-|
| `.text` in place | 0x3ff884 | 0x40c9d9 (**+53,589** bytes, of the 54,704 the two runs span) |
| LINK 7 image bytes differing, compact / patched | 192,677 / 190,669 | **140,782 / 138,774** (-51,895) |
| strict, at the original's address / byte-exact | 18,725 / 16,568 | 18,882 / 16,766 |
| seq3 | 293 | 291 |

Strict gained 157 at address (the 155 and the two copies) and 198 byte-exact: 41 callers had differed only in a
pointer into the shifted runs. No other symbol in the map moved, and all 420 of Camera.obj's `.text` COMDATs are
identical modulo `$L`/`$T` numbers. seq3 moved by only 2. It counts copies out of the original's order, and the 155
were in order, just 0x10 late. So rank the copies left by the span each one shifts as well as by count. A misplaced
copy at the head of a long run is worth more than many in a short one, and the image size and strict show it where
seq3 doesn't ([the strict text check](2026-11-28-0514-a-strict-text-check-compares-each-function-at-its-own-address-byte-for-byte-with-pointers-resolved-by-name-and-catches-identical-getters-of-a-shifted-block-counted-in-place.md)).

**Why the count cost fell on "BUSTED" alone.** The move puts the class's symbols after `"BUSTED"`, ProcessArrestCamOne's
own string literal, and ahead of `gHCM` (src/Game/Core/Camera.cpp:7413), so `"BUSTED"` goes -52 (44 → 56 mod 64) and
`gHCM`, `gHandShaker` and `persistantLampPostPosBirdy` keep their numbers. Only ProcessArrestCamOne (518500) references
the literal: its window is on TheText and `"BUSTED"` together
([11-14-2140](2026-11-14-2140-camera-cpps-three-windows-mapped-jointly-arrestcamone-on-thetext-and-busted-helichasecam-on-ghcm-and-ghandshaker.md)),
and Process_DW_HeliChaseCam (51a740), Process_DW_CamManCam (51b120) and Process_DW_BirdyCam (51b850) key on other
symbols. So 25 of crX cwprobe `--full`'s 26 rows are identical to main's, and 518500's goes from -15..+20 to -15..+8:
it fails where `"BUSTED"` + shift is 1..7 mod 64, so its first failing gap moves from shifts 21..27 to 9..15, and its
second gap (42..48) stays where it was. Camera's joint room stays -6..+6, as 51a740 still bounds it, and 518500's
upward margin, now +8, is still above that.
