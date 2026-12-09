# 2026-11-10: across four chunks

**Done:** 470100, 43e0e0, 536dc0, 536dd0, 404420, 4043e0, 420920, 420950 and 420980, header inlines that compiled files emit, at addresses where compiled code's calls to them already go.

**Learned:** listing every `config/aliases/` row whose label is an asm function and whose name a compiled object defines, then comparing each, finds these directly (26 of 209 rows matched as they are). One such match can still fail the link: `??0CVector@@QAE@XZ` matched at 404350 as well, but lights.cpp already places that name at 735fc0, the original having two copies, so 404350 stays in asm.
