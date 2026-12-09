# 2026-12-03: the symbols files get the sources' data names; config/aliases/ and config/labels/ go (#4873)

**Done:** `tools/linksymbols.py` no longer leaves out the names build.py's linker script used to set
(`script_names`: config/aliases/'s uncontested names, config/labels/'s labels, the libraries' labels). The compact and
normal exes' symbols files now list every public name of LINK's map, one name per address as before (config/'s names
first, then the map's at an address none of those has), LINK's own delay-load names still left out (`LINK_OWN`).
Both files go from 24,926 to 27,353 lines: **2,427 lines added, none removed or changed** (diffed against main's
build). Examples: `c8cfb0 ?padX2@@3MA`, `c97b24 RwEngineInstance`, `baa7a0 ?m_HelpMessage@CHud@@2PADA`,
`8cbb28 ?audioFileTypes@@3PAUtUserTrackFileType@@A`, `97fb08 ?nUnusedInit2@@3IA`, `c228b4 gpSeaBedTex`,
`8d6264 clumpTKList`, `c97c28 _RwD3DDevice`, `c980a0 _rwD3D9CPUSupportsMMX`. The file has the same 50 names at
two or more addresses as before (statics of one name in several units); the new names add none.

The issue counted 2,448 addresses; this build of main gives 2,427, and every address LINK's map has that the file
lacked and whose name the file's rules keep now has its line. Still left out, as before: LINK's own (the import
descriptors and thunks, `__imp_`, `__tailMerge_*`, `__sz_*`, `\177*_NULL_THUNK_DATA_DL*`, by `LINKER`/`LINK_OWN`),
HASP4's asm placeholders (`loc_`, `sub_`, `unk_`: about 500), and about 7,500 names with a `$`, which
export-symbols.py's rule leaves out for cl's guards and `$SG` strings but which also catches template members
(`?GetSlot@?$CPool@...`): those are a rule of the file's own, not the script's, and stay as they were.

**config/aliases/ and config/labels/ retired.** After that their only reader was modernlink.py's `/ALTERNATENAME`s
(`link7.aliases_for`, `link7.reference_names`), for names clang's objects ask for that nothing defines. There were
none: `modern.py --link` (clang 21.1.8, lld-link 21.1.8) on main's sources linked at its first link, with no undefined
name and so no alternate name. Gone: both folders (936 files each), config/libraries/*-references.csv (read only by
`libraries.labels`), `libraries.labels`/`label_name`/`section_name`, `build.ALIASES`/`LABELS`,
`link7.aliases_for`/`reference_names`, modernlink.py's check for the matching map (it reads none now) and its retry
with alternate names: a name lld-link says nothing defines is an error to define in src/, as for LINK. reorder.py's
`config_names` and batch.py's allowed paths lose the two folders; docs/workflow.md's hand-check line, the match-chunk
skill, docs/decompiling.md and ide/README.md say so.

**Next:** nothing in the build reads config/ for names but config/matched/, config/data/, config/libraries/ and
config/functions.csv.
