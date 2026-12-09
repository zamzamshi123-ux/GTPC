# gb4: CTrain::DoTrainGenerationAndRemoval closer, and what was tried on three other drafts

## Done

- `CTrain::DoTrainGenerationAndRemoval` (6f7900, #284) is a closer draft: 833 bytes off to 76 (54 instructions to 29).
  With the station loop as a `while` the logging compiler scores `SetTrainSpeed` at 84, so it's called as in the
  original, and the frame is the original's 0x40. `SearchFreq` set before `CamFromTrackToCreateTrain`, and the train's
  `pTrain` set before `bAllFarAway`, give the original's scheduling there. What's left is the SF track's search loop,
  whose distance cl squares y first in, where the original keeps the y difference on the x87 stack.
- Comments updated with what was tried on `CWeapon::DoBulletImpact` (73b550, #39) and `CProjectileInfo::Update`
  (738b20, #329).

## Learned

- The inline weight of a call follows the control flow ahead of it as written, loops included, however far back:
  `docs/symptoms/2026-11-11-1540-a-calls-inline-weight-follows-the-loops-and-branches-ahead-of-it.md`. It didn't carry
  to `CProjectileInfo::Update`, whose `GetRandomNumberInRange(0, 100)` sits at 56 against 74 and only an extra test
  moved it.
- `DoBulletImpact`'s listing shows cl packing the block locals into the slots of `this`, `pWeaponInfo` and
  `pPlayerPed`, never an argument's home; argument copies and struct pads ahead of it change no byte.

## Left

- 6f7900: the SF loop's x87 order (a TrackCoors or difference local, FromSubtract, a CVector2D, a dead PreviousNode,
  `== true` and a `for` didn't move it).
- 73b550 and 738b20: as their comments say.
