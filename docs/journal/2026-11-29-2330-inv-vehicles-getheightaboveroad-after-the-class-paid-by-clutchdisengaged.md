# 2026-11-29: #3751 (inv) Vehicle's GetHeightAboveRoad after the class, paid by ClutchDisengaged's declaration

**Asked (maintainer, after #4406):** land Vehicle's GetHeightAboveRoad form, an `inline` after CVehicle's class, as
FAKEMATCH under its own cleanup issue. Pay for it so that carctrl 430050 and PedGroup 5f8180 keep the room main has,
using backed declarations first. This is under the user's new allowance for tagged invented payments, if needed.

**Answer:** it lands under #4408, with a payment that isn't invented. Every count-fragile window is exactly main's.

## The form and its cost

GetHeightAboveRoad is declared in class, with its body unchanged, defined `inline` right after the class in Vehicle.h.
Vehicle.obj then writes the copy at the original's place: 6d63f0, after VehicleDamage at the end of CVehicle's vtable
group (vtx's f1, #3750 7250794051). Bmx's #4396 has the same mechanism.

Measured alone (#4406's run), it moves Vehicle.h's readers as a +1 shift:
- carctrl 430050 goes -3..+2 → -3..+1;
- PedGroup 5f8180 goes -3..+1 → -3..+0.

The out-of-class definition is one symbol more than the in-class body.

## The payment

The payment takes out `bool ClutchDisengaged() const;` from CVehicle, which costs 1 symbol (header-pool.py's model:
1 for a body-less function with no parameters). PC has no such function:
- no matched row, label or alias in config/, and no symbol in any build/src object;
- nothing in src/ names it;
- libGTASA only declares it (Android's Vehicle.h:425, DWARF Vehicle.h:370), and no Android unit defines it.

That makes it a negative payment under rmd's rule (2026-11-23-1420): a declaration of something PC doesn't have may be
taken out to pay for a change. It came in with #2500's DWARF declarations, which were added before the "PC must have the
thing" ruling. It sits in the class ahead of the form, so it reaches the same units' keys.

## Measured

On main 4f1902a2c (after #4406, #4404 and #4403):

| | main | this branch |
|-|-|-|
| build | `matches` | `matches` |
| seq2 copies out of order | 142 | 141 (GetHeightAboveRoad fixed, 0 new) |
| own functions out of place | 0 | 0 |
| LINK 7 image, bytes differ (compact / patched) | 14,667 / 13,236 | 14,601 / 13,170 (-66) |
| `.bss` | | 0 of 473 objects differ from main's |

**Count windows** (`count-windows.py --shifts -3:3`, every count-fragile function): identical to main's, function for function, including
carctrl 430050 at -3..+2 and PedGroup 5f8180 at -3..+1. Each was mapped against a build of its own tree.

## Gates

All pass on this branch's tree (main 4f1902a2c + the commit), each one run on its own:
- build.py `matches`; gta_sa_original.exe sha256 starts 23343eaae1b8ec10, and gta_sa.exe equals config/gta_sa_patched.sha256;
- `try-func.py --all`: 0 failed;
- `build.py --nonmatching --link-only`: built;
- check-relocation.py: 0 bytes differ with no pointer to explain them;
- `link7.py --nonmatching --check`: exit 0;
- `gen-ide.py --check` and `check-build-tools.py`: exit 0;
- the ld relink after LINK 7 `matches`.
