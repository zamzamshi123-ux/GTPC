# cp1: a second sweep of the unreferenced inline copies

## Done

67 still-asm copies match, from the file whose real code comes first after them in `.text` (2026-11-11-0741). The
sweep compared every function of every `build/src/*.obj` of a matching build of main, relocated fields zeroed, with
each still-asm Game function (the rest of its slot `90` or `cc`). An address was kept when:

- no still-asm function of another unit sits between it and that file's first matched function, other than copies;
- after dropping the names matched at other addresses, or aliased to other labels, one name was left; or several were,
  and only one name's references all land where its symbols are aliased or placed, worked out as the original's
  target minus the compiled addend (2026-11-11-0907), each other name having a reference that lands elsewhere. Names
  only other files emit are ruled out the same way, from the object that emits them;
- the file after the run emits that name, no object whose file starts lower in `.text` does, and no other address has
  it as a name still possible;
- not std::, and not in an issue another contributor holds (the Audio units, #14, #15, #62, #67, #70, #94, #165,
  #224, #257).

`try-func.py --accept` from that file then took each one.

## Left

- `46a6f0`, `46a700`, `46a710` (`CRopes::GetPlayerToControlDockCrane`, `...BuildingSiteCrane`,
  `...NotControlAnyCranes`): the bytes match, but the name check says `?PlayerControlsCrane@CRopes@@2HA went to
  controlledCraneNumber`, as 2026-11-11-0641 found.
- 89 copies the same sweep ties that are in held issues or whose file is (`40eff0`, ColModel.cpp's), 340 addresses with two or more names still possible, 39 where
  every name has a reference landing elsewhere, and 40 whose one name the file after the run doesn't emit.
