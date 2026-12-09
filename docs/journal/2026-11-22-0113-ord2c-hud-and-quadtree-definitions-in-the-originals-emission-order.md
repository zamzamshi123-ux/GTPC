# 2026-11-22: #3750 (ord2c) hud.cpp's and QuadTree.cpp's definitions in the original's emission order

**Done:** moved function definitions (whole, with the comments right above them, nothing else changed) in hud.cpp
(12 out of place to 3) and QuadTree.cpp (4 to 2, redone on main's current text), and renamed the two function-static
guards hud.cpp's move renumbers in config/data/Game/FrontEnd/hud.csv (`?$S16@?4??DrawBustedWastedMessage@CHud@@...`
is now `?$S17@...`, and DrawSuccessFailedMessage's goes from S17 to S16). No byte of the build changed; every gate
passed. The before and after counts of `link7.py --compare` are in the pull request.

**Learned:** build.py's `isn't in a data section` after a reorder is a config/ row naming a guard by its old number:
compare the config names for the source with the new object's symbols and rename by the part after the first `@`
([symptom](../symptoms/2026-11-22-0113-the-order-search-takes-seconds-when-seeded-and-limited-to-a-functions-neighbours.md),
in ord2a's pull request).

**Next:** what's left of #3750 is listed on the issue.
