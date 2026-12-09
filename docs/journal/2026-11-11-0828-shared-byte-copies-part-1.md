# Inline copies whose bytes several names share, part 1

## Done

- 80 unreferenced inline copies from `404360` to `4c5520` match, each recorded under the file whose own code comes
  first after it. Several compiled functions have each one's bytes (2 to 167 names, the relocated fields masked), but
  only one of those names is emitted by the file after the copy's run.

## How they were tied

- The sweep of `kv8d3` (every still-asm game function against every function in the build's objects, relocated fields
  masked, each tied to the first `NODUPLICATES` function after it) left these because more than one name has the bytes.
- Of those names, kept the ones the file after the run emits, that no earlier file in `.text` emits too, and that aren't
  matched or aliased anywhere. A copy was kept when exactly one name was left, and that name was left at no other address.
- `try-func.py` then said `matches` for each, which checks every relocation's target too. Where the bytes read a global
  or call something, that target is what tells the names apart: `4a11c0`, labelled `_ZN12FxSystemBP_cD0Ev` from Android,
  calls `sub_49ea70`, which is `FxEntitySystem_c`'s destructor (matched in fx.cpp), so it's `FxEntitySystem_c`'s scalar
  deleting destructor.
- Left out: copies whose run or file is in a claimed issue (the audio files, Camera.cpp, carctrl.cpp, Events.cpp,
  gamelogic.cpp, gangwars.cpp, the script files, cargen.cpp, ColModel.cpp, ColSphere.cpp, PedModelInfo.cpp,
  PtrList.cpp, TaskCollisionResponse.cpp, TaskJumpFall.cpp, TaskPlayer.cpp, WaterLevel.cpp, PointLights.cpp,
  Sprite.cpp).

## Next

- 158 more pass the same test, in two more pull requests.
- 127 have two or more names left from the file after them: try each, as a relocation's target may leave only one.
