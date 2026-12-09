# 2026-11-30: ~CVehicleCamTweak after CCamera's class, paid by CCam::PrintMode's declaration (#4475, FAKEMATCH #4442)

**Done:** Camera.obj's last copy out of order, CCamera::CVehicleCamTweak::~CVehicleCamTweak (509800), is in place,
with every count window as main's. The form is fpc's from #4456 (closed; its taskallocator half is #4560): the
destructor is defined after CCamera's class, so its copy comes after GetGaitSway and GetBlurType (5097e0, 5097f0) as
the original's run has it (FAKEMATCH #4442). That form cost every unit reading Camera.h one symbol, narrowing Stats
55a780 and PedGroup 5f8180. Here the symbol is paid back in the same header: CCam::PrintMode's declaration is taken
out. It's one of the DWARF's declarations (Camera.h:297-306) that PC has no function for (no matched row, label, alias
or symbol anywhere in config/, and no use in src/ or asm/), so it's a negative payment as decompiling.md allows.
Measured on main cbbc1a561:

| | main | this |
|-|-|-|
| build | `matches` | `matches` (normal exe too) |
| copies out of order (seq2) | 80 in 23 objects | **79** in 22 (1 fixed, 0 new) |
| own functions out of place | 0 | 0 |
| LINK 7 image (`--link-only --link7`) | 5,941 bytes differ | **5,919** |
| `.bss` (bssdump) | | 0 of 473 objects differ |

`count-windows.py --shifts -2:2 --check config/count-windows.csv` passes with every window exactly main's: Stats 55a780
-0..+2, PedGroup 5f8180 -2..+1, ControllerConfig 52fe10 -1..+2, the rest -2..+2 (4e6f60 -2..+0). An out-of-class
no-parameter destructor and a body-less no-parameter declaration are one symbol each, both ahead of every key.

**Next:** the form stays tagged until #4442 finds what else made cl write the destructor after CCamera's inlines.
