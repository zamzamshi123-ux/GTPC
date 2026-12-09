# 2026-12-04: speech: missing voices and misfiled lines (GTA_FIXES, from SilentPatch, sp3, #5007)

**Done.** SilentPatch's voice and speech-table fixes (SilentPatch for GTA SA, MIT, by Silent, used with his
permission), rewritten as plain source under `GTA_FIXES`. Its changelog's lines: "WMYSGRD, BMYPIMP, VBFYST2 and Maccer
now have voices", "SBFYSTR and SWFYSTR now have their correct voices", "VWMOTR1 now uses his correct lines when getting
mugged", "multiple unused dialogue lines for girlfriends and shopkeepers have been re-enabled", "barbers, tattoo
artists and the AmmuNation vendor now say their dialogue lines when CJ spooks them", "restored the gang taunt voice
lines against Los Santos Vagos, Triads, San Fierro Rifa, and Da Nang Boys", "restored several incorrectly assigned CJ's
voice lines for stealing cars from women", "FAM3 voice lines reacting to the player attacking him are now properly
assigned", "LAPDM1 voice lines for arresting criminals are now properly assigned" and "hostile gangsters now play extra
taunt lines towards CJ when attacking him" and "CJ now cheers after taking over certain districts". They're one PR because all but
three small ones are the same start-up fix-up of the speech tables.

**Cause, in our source and data.**
- *Turf cheers.* `CGangWars::CheerVictory` has the nearest member of CJ's group say `CONTEXT_GLOBAL_TAKE_TURF_*` for
  the district just taken, but those contexts are mapped for no ped type (`gSpeechContextLookup`'s row all -1), and
  the lines are CJ's (`CONTEXT_PLY_TAKE_TURF_*`, recorded in one mood). It also tells the districts apart by the zone's
  info label (GAN1, LIND1a, ... in info.zon), where the names it tests (GAN, LIND, ...) are the text labels. SilentPatch
  has CJ say it (444059), compares the text labels (the twelve `stricmp` calls from 44408b) and adds the player
  mappings.
- *BMYPIMP, WMYSGRD.* `CFileLoader::LoadPedObject` looks peds.ide's voice names up with
  `CAEPedSpeechAudioEntity::GetVoice`, whose gen table spells two of them otherwise: peds.ide's `VOICE_GEN_BMYPI` is
  `VOICE_GEN_BYMPI` there, `VOICE_GEN_WMYSGRAD` is `VOICE_GEN_WMYSGRD`. The lookups fail (-1): no voice. SilentPatch
  retries the two calls (5b75ab, 5b75bd) with the table's spelling.
- *SBFYSTR, SWFYSTR.* peds.ide gives them `VOICE_GEN_SBFYST` and `VOICE_GEN_SWFYST`, other models' voices, though the
  table has `VOICE_GEN_SBFYSTR` and `VOICE_GEN_SWFYSTR` with sound banks of their own. SilentPatch corrects that exact
  line in `LoadPedObject`'s sscanf (5b749d).
- *Maccer.* `GetVoiceAndTypeForSpecialPed` finds a special model's voice by name in `gSpecialPedVoiceNameLookup`;
  Maccer's entry, with his voice (`VOICE_GNG_MACCER`, gang), is named "macca", but the model is maccer (gta3.img has
  maccer.dff, no macca), so he had none. SilentPatch puts "maccer" in a free slot.
- *Lines under the wrong context.* Each ped type's table (`gGenSpeechLookup`, `gGfdSpeechLookup`, `gPlySpeechLookup`,
  `gGngSpeechLookup`, `gEmgSpeechLookup`) gives a voice's sound range per specific context. Some lines are filed under
  a context nothing maps to, the right one empty: VBFYST2's under `CONTEXT_GEN_CHA`, `RUN_FROM_FIGH`, `SAVE`, `SHOCKE`
  (for `CHAT`, `RUN_FROM_FIGHT`, `SAVED`, `SHOCKED`); VWMOTR1's under `MUGGING` (for `MUGGED`); five shopkeeper voices'
  under `CONTEXT_GFD_SHOOT_GENERIC` (for `SHOP_CLOSED`, their spooked lines) and one under `CAR_ON_FIRE` (for
  `CAR_FIRE`); eight of CJ's voices' under `CONTEXT_PLY_JACKING_CAR_FEMALE` (for `JACKING_CAR_FEM`, which the global
  `CONTEXT_GLOBAL_JACKING_CAR_FEM` maps to); FAM3's under `CONTEXT_GNG_ATTACK_PLAYER_LIKE` (for `ATTACK_BY_PLAYER_LIKE`);
  LAPDM1's (and one other cop voice's) under `CONTEXT_EMG_ARREST_CRIMINAL` (for `ARREST_CRIM`). Read from our tables
  with a script: every source has lines, every destination is empty.
- *Contexts not mapped for a ped type.* `gSpeechContextLookup` maps each global context to a ped type's specific one,
  -1 for none. Eighteen conversation and reaction contexts (`CONV_IGNORED`, `GUN_COOL`, `LIKE_DISMISS_REPLY`, the
  twelve `PCONV_*`, `SAVED`, `SHOCKED`, `TRAPPED`, `GUN_RUN`) have no girlfriend/shopkeeper entry though that table has
  lines for them (2 to 10 voices each), and `ABUSE_TRIAD`, `ABUSE_RIFA`, `ABUSE_DA_NANG` have no gang entry though
  `CONTEXT_GNG_ABUSE_GANG_TRIADS`, `_SFR`, `_DNB` have 13, 4 and 9 voices' lines.
- *The Vagos taunt.* `CTaskComplexGangLeader::DoGangAbuseSpeech` picks a taunt by the target's gang but has no case
  for `PEDTYPE_GANG3`, the Vagos, whose `CONTEXT_GLOBAL_ABUSE_GANG_LSV` is mapped and recorded. SilentPatch adds it in
  front of both calls (660248, 66069e).
- *Gangs attacking CJ.* `CTaskComplexGangLeader::DoGangAttackSpeech` lets the player through its test but has a line
  only for the Ballas, Vagos and Aztecas as targets, so a gang member attacking CJ said nothing, though
  `CONTEXT_GLOBAL_ATTACK_PLAYER` maps to the gangs' context 68 with 18 voices' lines. SilentPatch says it for the player
  (its wrapper of the call at 626a5b, in `CTaskComplexKillPedOnFoot::ControlSubTask`).

SilentPatch does the table moves and mappings at start-up (its `Patch*SpeechContexts`), moving a voice's range only
when the source has one and the destination doesn't, and mapping a context only where it's -1.

**The change.** Under `#if defined(GTA_FIXES)`: `GetVoice` also takes the two peds.ide spellings; `LoadPedObject`
corrects the SBFYSTR/SWFYSTR line before the lookup; the special-ped name is "maccer" (a rename where SilentPatch
adds an entry: no model is called macca); `CAEPedSpeechAudioEntity::FixSpeechLookups`, called at the end of
`StaticInitialise`, does the moves and mappings above with SilentPatch's conditions (so it's idempotent);
`DoGangAbuseSpeech` has the Vagos case; `DoGangAttackSpeech` says `CONTEXT_GLOBAL_ATTACK_PLAYER` when the target is
the player; `CheerVictory` (duplicated under the switch, the original intact in `#else`) has CJ cheer and compares
`TextLabel`, with the twelve player mappings added in `FixSpeechLookups`. SilentPatch's `SHOOT_GENERIC` mappings, which it adds only for mods
("currently unused"), aren't taken.

**Checked** with a headless probe (the Linux port with the side-by-side scene hook, built with `GTASA_FIXES` on and
off), at a scene's start:
- the models' voices: WMYSGRD (71) -1 without the fix, 203 (`VOICE_GEN_WMYSGRD`) with it; BMYPIMP (249) -1, 33
  (`VOICE_GEN_BYMPI`); SBFYSTR (256) 93 (SBFYST's), 94; SWFYSTR (257) 125 (SWFYST's), 126; VBFYST2 (244) 141 in both;
- the tables: VBFYST2's `CHAT` empty and `CHA` 0..4 without, the other way round with; VWMOTR1's `MUGGED` empty and
  `MUGGING` 118..120 without, swapped with; a shopkeeper's `SHOP_CLOSED` -1 without, 10..13 with; CJ's
  `JACKING_CAR_FEM` -1, 62..66; FAM3's `ATTACK_BY_PLAYER_LIKE` -1, 34..38; LAPDM1's `ARREST_CRIM` -1, 4..7;
- the mappings: the Triad, Rifa and Da Nang taunts' gang entries -1 without, 67, 66 and 109 with; `CONV_IGNORED` and
  `GUN_RUN`'s girlfriend entries -1, 9 and 107;
- the special peds: no "maccer" entry without; with, slot 21, voice 23 (`VOICE_GNG_MACCER`), gang.
The Vagos and attack taunts and the turf cheers by reading only (the mappings and labels read with a script). Nothing was heard: the headless build has no audio output.

**Next.** #5007's list: the weather conversations (its own PR).
