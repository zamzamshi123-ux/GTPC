# A file's declarations among its functions block its reorder, and can be gathered ahead of them

Family: tools

**Symptom:** `reorder.py` finds no better order for a file (or one that only gets a few functions back), while its
model, with the placement rule off, predicts far fewer out of place. Camera.cpp after #3916: 82 out of place, the
neighbour search 70 predicted (and that order flipped ProcessArrestCamOne), the rule off 19. The rule keeps a function
below every non-function item declaring a name it uses, and Camera.cpp had 222 of them (class CIdleCam,
CHeliCamSettings, enums, `#define`s, externs and its data definitions) among its functions, so CIdleCam's members
(50a160-50a360) couldn't go above ~CCamera (50a870) and so on.

**Try:** move every non-function item that sits between the file's first function and its first count-fragile function
to just before the first function, keeping their order, then search. cl lays out a unit's `.data` and `.bss` in the
definitions' order wherever functions come between them, so it keeps every byte (build.py matched at once), and as no
item crosses a count-fragile function, the symbols ahead of each are the same and their windows don't move. Searching
then with "every function keeps its side of each count-fragile function" added to the rule keeps the windows as well:
Camera.cpp came out at 31 with all four (518500, 51a740, 51b120, 51b850) unchanged. A static guard can still be
renumbered (`?$S16@?1??KeepTrackOfTheSpeed@...` became `?$S37`): rename its config/data/ row as reorder.py does.
Comments in the gathered block that say "here", "above" or "below" about functions need a look.
