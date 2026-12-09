# 2026-11-15: count-fragile windows re-measured after the cache fix (fisweep)

**Done**
- `tools/verify-cache.py --cache build` on this worktree's cache: 468 cached objects checked of 1832 keys, 0 bad.
  `build.py` on ab0136e52: `matches`.
- Shift maps from 0 to 84 for every matched function of Camera.cpp, Stats.cpp, Init_overlay.cpp,
  ControllerConfig.cpp, PedGroup.cpp, shopping.cpp, EventHandler.cpp, train.cpp, carctrl.cpp and specialfx.cpp. They
  were made in three ways: `/FI` at the top (one file per N, eight `try-func` runs at once), and N struct pads after
  WeaponInfo.h:254 and after ModelInfo.h's `AddPedModel` line (each unit's run in parallel for one N). The maps are
  in symptom 2026-11-15-0845-*.
- Checks on the method. Every map has period 64. Thirty points re-run one at a time agree. Pads at the top of the .cpp
  agree with `/FI` at 14 edge points. `il-dump.py` shows an empty `/FI` file moving `TheCamera`, `gHCM` and
  `gHandShaker` by 1 and five declarations by 6. Five pads at WeaponInfo.h:254 move `gHCM` by 5 and leave
  `TheCamera` where it was.
- Symptom 2026-11-15-0141 corrected: the "`/FI` isn't a uniform shift" claim is retracted. It came from copies13's
  sweep writing every N to one `/FI` path while the cache key (before #2572) covered only the path. copies13's journal
  has a note.
- y2m's #2511 rule ("file-scope declarations change nothing" for 430050 and 723750) checked again. y2m's `sweep.sh` used
  one path per N but re-ran other declaration kinds over the same paths, so only the first kind was real. Fresh, it
  holds for 723750 (one body in 46 compiles) but not for 430050. Symptom 2026-11-14-1956 and its journal have notes.

**Learned**
- `/FI` of N declarations is a shift of N + 1, the same as N + 1 pads at the top of the file. A header line is
  different only where the function reads symbols on both sides of it. Of the fragile functions, that's 518500 at
  both lines measured (-1..+8 at the line, -20..+8 at the top) and 52fe10 at +43.
- 430050 is count-fragile now that it matches (#2544): it fails at +18..+19 and +36..+38. The tightest units are
  still PedGroup (0 only), Init_overlay (0 only) and Stats (0 and +1).
- Init_overlay has no room in either direction: -1 and +1..+15 fail.
- copies2's maps at ModelInfo.h's line were made by editing the header, so the cache bug didn't touch them, and they
  agree with these. Maps made with header or file edits (fix2544, up2559, hdrcopy, copies2) are sound. Only `/FI`
  sweeps that wrote one path with different contents are suspect (copies13's fisweep, y2m's sweep.sh).

**Decided:** docs only, no source or pad changes.

**Next:** a change that adds symbols to PedGroup.cpp, Init_overlay.cpp or Stats.cpp has to cancel them exactly
(Stats can take +1). Re-measure after anything lands that changes a header these units read.
