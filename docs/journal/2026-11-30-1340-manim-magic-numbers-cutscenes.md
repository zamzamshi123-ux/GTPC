# 2026-11-30: (manim) magic numbers: the cutscene manager (#4583, part of #4452)

## Done

- `Animation/CutsceneMgr.h`, all marked `// real name unknown`:
  - the name lengths `CUTSCENE_NAME_LENGTH` (8), `CUTSCENE_ITEM_NAME_LENGTH` (32: a .cut file's object, animation,
    effect and frame names; the `31`s are `CUTSCENE_ITEM_NAME_LENGTH - 1`), `CUTSCENE_TEXT_KEY_LENGTH` (8) and
    `CUTSCENE_LINE_LENGTH` (1024);
  - the tables' sizes `MAX_CUTSCENE_OBJECTS`, `MAX_CUTSCENE_ATTACHMENTS`, `MAX_CUTSCENE_HIDDEN_ITEMS` (50 each),
    `MAX_CUTSCENE_TEXT_OUTPUT` (64), `MAX_CUTSCENE_PARTICLE_EFFECTS` and `MAX_UNCOMPRESSED_CUTSCENE_ANIMS` (8), and
    `CUTSCENE_DIR_SIZE` (512);
  - `CUTSCENE_CLEAR_AREA_RADIUS` (120), `CUTSCENE_PLAYER_SAFE_EXTINGUISH_RANGE` (10000), `CUTSCENE_NEAR_CLIP` (0.1),
    HideRequestedObjects' `CUTSCENE_HIDE_SEARCH_RADIUS` (1.5) and `CUTSCENE_HIDE_MAX_FOUND` (32), and
    UpdateCutsceneObjectBoundingBox's `CUTSCENE_OBJECT_MIN_RADIUS` (20).
- Existing names: Ped.h's `NUM_WEAPON_SLOTS` for the kept weapons (both units), ModelIds.h's `MODEL_MALE01` (7) and
  `MODEL_CUTOBJ01`..`MODEL_CUTOBJ20` (300-319, the special cutscene objects and their col models), CdStream.h's
  `CDSTREAM_SECTOR_SIZE` for cuts.img's positions and sizes, and AudioTracks.h's `AUDIO_TRACK_CUTSCENE_*` in
  musicNameIdAssoc (140 ids; the DWARF's values, checked against the enum). The text keys' upper-casing `-= 32` is
  `-= 'a' - 'A'`.

About 250 literals.

## Decided

- CutsceneMgr_overlay.cpp now includes AudioTracks.h, ModelIds.h and CdStream.h; the build still matches
  with them: matches, try-func 0 failed, check-relocation 0 unexplained bytes.
- Left: `MakeSpaceFor(size << 10)` (the original's own scale, not a sector size), the ms-to-seconds `1000.0f`s,
  `RemoveWeaponAnims(0, -1000.0f)` (the callee's argument) and ms_iAttachObjectToBone's 3 columns (the CUTS_ATTACH_*
  enum's count).
