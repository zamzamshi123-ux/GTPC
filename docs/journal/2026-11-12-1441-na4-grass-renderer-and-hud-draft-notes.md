# 2026-11-12: Grass renderer and hud draft notes (na4)

**Done:** `CGrassRenderer::DrawTriPlants` (5dad00, #227) has the original's alpha branch now, an if/else with srcAlpha
stored in the fall-through arm (641 to 642 bytes, but its mnemonic stream is 6 instructions closer). Its comment says
what's left: cl counts the outer loop down where the original keeps TriIdx counting up and steps three pointers.
`CHud::DrawHelpText` (58b6e0, #185) is unchanged; its comment now says why its flag tests differ (0 in ebp, which has
no byte register).

**Learned:** comparing two listings by mnemonic, with registers, immediates and addresses masked
(difflib over the two columns of `try-func.py --diff`), separates structural differences from the shifted offsets
that dominate the byte count in a long draft.
