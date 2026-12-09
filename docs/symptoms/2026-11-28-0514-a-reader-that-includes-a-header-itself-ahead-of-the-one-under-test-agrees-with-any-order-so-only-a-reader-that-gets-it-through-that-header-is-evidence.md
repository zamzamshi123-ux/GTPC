# A reader that includes a header itself, ahead of the one under test, agrees with any order, so only a reader that gets it through that header is evidence

Family: calls

**Symptom:** you're backing an include order inside a header H (H includes X before Y, or X at its tail) by the
original's copy runs, as
[11-27-0958](2026-11-27-0958-libgtasa-records-no-include-order-so-the-originals-copy-order-is-the-evidence-a-header-pair-wrong-in-every-unit-is-an-include-inside-a-header-and-in-one-unit-a-cpp-include.md)
says to, and several readers of H agree with the order. Counted as backing, they make the case look stronger than
it is. Two audits this round found that most of them weren't evidence:

- **#4303** (Events.h: Vehicle.h ahead of Ped.h, Wanted.h between Ped.h and PlayerPed.h). cheat.obj agrees:
  CVehicle::SetCarDoorLocks (438400) comes ahead of CPed::GetPlayerData (438410). But cheat.cpp includes Automobile.h
  (:23, which brings Vehicle.h) and PlayerPed.h (:24, which brings Ped.h) itself, ahead of Events.h (:33), so its order comes from its own list and would be the same under any Events.h. carai.cpp includes
  Events.h (:13) before Wanted.h, Ped.h and PlayerPed.h (:15, :22, :23), so it meets them through Events.h first. That
  makes carai the only reader that is evidence (aud122, #3750
  [7233199440](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7233199440), with aud103's
  caveat).
- **#4306** (Events.h's tail without TaskAttack.h and PedIntelligence.h). cheat (Events.h, then PedIntelligence.h),
  PlayerPed (Events.h, then TaskAttack.h), carai, carctrl, script11 and script12 all agree, but each includes the
  header itself: cheat.cpp:34, PlayerPed.cpp:5 and :38, carai.cpp:20, carctrl.cpp:43, script11.cpp:37 and
  script12.cpp:41-42. Their runs come from those lines, which give the same order with the old tail or without it, so
  they can't tell the two Events.h's apart. The readers that saw the two headers only through Events.h were script5 and
  Automobile, the two that stopped compiling without the tail. Neither keeps a copy of either header in the original,
  so they say nothing (aud123, #3750
  [7234376011](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7234376011)).

**Try:** before counting a reader, check how it reaches the headers in question:

- **Agrees, not evidence:** the reader's own list brings X or Y in before H does. Its run comes from its own lines.
  The same goes for a reader line a PR adds to put back a place the header used to give (#4306's carai, carctrl,
  script11 and script12 lines). Every address they cite can check out and they still prove nothing about H.
- **Evidence for H's order:** the reader meets X and Y first through H. Like carai for #4303, it is the only kind that
  tests H's own lines.
- **Evidence against a tail include:** headers the reader includes itself, after H, whose copies sit between H's
  copies and X's. If H's tail had included X, X's copies would come first. Events.obj (EventHandler.h, EventGroup.h,
  TaskAnims.h and TaskGoTo.h at 4abd20-4abd70, ahead of TaskAttack.h's 4abd80), EventHandler.obj and script8.obj
  each show that for Events.h's old tail. The only way out is a tail that brought those headers in too, which is
  contrived.
- **No evidence at all:** the reader keeps no copy of X or Y. A kept-copy run only shows the copies an object was the
  first in link order to define. The copies it discards say nothing, and they can move with no sign in the image
  ([the discarded-copies file](2026-11-28-0514-an-include-move-can-reorder-the-copies-link-discards-in-objects-that-dont-keep-them-so-the-image-shows-nothing-and-only-a-per-object-compare-sees-it.md)).

The same Events.obj run was read both ways. #4265 (the maintainer's inc) read "Events.h's copies come ahead of
TaskAttack.h's and PedIntelligence.h's" and moved the two includes from Events.h's top to its tail. #4306 read the
same run with Events.cpp's own includes in mind: EventHandler.h, EventGroup.h, TaskAnims.h and TaskGoTo.h come in
between, so the two are Events.cpp's lines, not Events.h's. Neither reading is wrong about the addresses. The second
counted what the reader includes itself.

So the 11-27-0958 rule "a header pair wrong in every unit is an include inside a header" should count only the units
that get the pair through that header. Then write the backing with its strength: aud123 called #4306's **strong**
against the old tail and **moderate** for "the original's Events.h included neither". By the same test, PedGroup.h
(Events.obj's GetCurrentEvent at 4abf70, after the task headers' copies) isn't in that tail either, and the tail
still has it (Events.h:2045).

Tools, in zsrv's scratch (not the repo's): aud122's `fm/aud122/kit/readers.py REPO EMU REAL HDR` prints every reader
of HDR with the original's copy run as header runs and the place of each header in our include walk (inc2's model).
aud123's `fm/aud123/kit/runs.py EMU SRC OBJ` gives one object's run by header. aud122 checked the first parse of each
header with `clang -H` (carai: Placeable.h at line 42, the first audio header at 61).
