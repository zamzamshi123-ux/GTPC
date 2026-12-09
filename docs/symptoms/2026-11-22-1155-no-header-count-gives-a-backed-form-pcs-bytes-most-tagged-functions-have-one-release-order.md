# No header count gives a backed form PC's bytes: most tagged functions have one release order

Family: locals

**Symptom:** a FAKEMATCH function where Android's text, which libGTASA's rows and DWARF back, compiles a few bytes off
PC's, and the original's headers surely differed from ours (more or fewer declarations ahead of the function), so you
wonder whether the original's symbol count is what turned the bytes round. crY (2026-11-22) took all 67 of trt's
backed-form variants for 42 open tags (the backed text each tag says the original had) and compiled each under every
release order a symbol-count shift can give it: a logging compile of the variant's unit (crU's `cwlogs.py`, the
function's table of unused constants), crU's model (`cwscan.release`) over the 64 top-of-file shifts and the 64
own-stream shifts, and one `try-func.py` at a sample shift of every order other than shift 0's (325 compiles). None
matched. 41 of the 67 variants have ONE order (no unused constant that a shift moves), so no count, top-of-file or in the
unit's own stream, can change their code at all; they include most of the swapped-x87-operand tags (#1640, #1162,
#1985, #2151, #2968, #2713, #2504, #2814's TaskAttack site). The rest (2 to 51 orders: CPickup::Update
51, CTaskSimpleFight::ProcessPed 40, PlayerControlFighter 29, DoHeadLightBeam 27, DoesPlayerWantNewWeapon 25,
CBrightLights::Render 23, ProcessCommands0To99 20, ParseToken and ProcessAIHeli 16, ...) differ at every order, and in all
but one (ProcessPed: 2 of 39 orders move the difference elsewhere) by the same bytes as at shift 0: the release order
doesn't reach the site.

**Try:** don't look for the missing piece in the headers' counts: for these sites it is in the function itself (a
temporary's C2 number, a paren node, an inline's form; crC/crK/crL). Check a new site the same way before paying for a
header experiment: `crY/bin/csweep.py <variant>` logs the unit once and prints the number of release-order classes; one
class means no count can matter. A class reachable only by moving keys from the middle of the unit (a declaration
between two of the function's keys, `crY/bin/midcls.py`) exists for 10 variants (CPickup::Update 234, ProcessPed 80,
PlayerControlFighter 31, ProcessAIHeli 13, ...) and wasn't swept. Kit: `~/.cache/gtasa-pc/research/crY/` (csweep.txt per
variant, res/ every try-func output, logs/ the variants' constant tables).
