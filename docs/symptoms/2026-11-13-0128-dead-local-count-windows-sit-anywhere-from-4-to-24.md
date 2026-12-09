# Dead-local count windows sit anywhere from 4 to 24: screen 0 to 47

Folded into docs/decompiling.md#count-fragile-functions on 2026-11-14.

Family: locals

**Symptom:** a draft whose remaining difference is an x87 operand or stack order that no source form moves. Earlier
"1-8 valued locals" probes showed no change, and the draft is still put down to a count.

**Try:** screen 0 to 47 unused `int nUnusedN = 0;` locals at the top of the body in one gp3b batch
(`/home/owner/.cache/gtasa-pc/helpers/tiny7/screen.py`). The working counts form narrow windows, far apart from one
function to the next:

| Function | Address | Working counts | Result |
|---|---|---|---|
| `CEntity::PreRender` | 535fa0 | 4 or 7 | matches |
| `CTrain::DoTrainGenerationAndRemoval` | 6f7900 | 20 to 24 | matches |
| `CMenuManager::PrintMap` | 575130 | 9 or 10 | 881 -> 9 bytes |
| `CPlane::PreRender` | 6c94a0 | 8 or 16 | 17 -> 7 normalised instructions |

Over 85 drafts (2 failed to parse), 11 moved and the rest didn't move at all. A match this way needs a FAKEMATCH
issue (#2099, #2101). The window says how many more symbols the original's function has, so look for the locals or
temporaries it really had.
