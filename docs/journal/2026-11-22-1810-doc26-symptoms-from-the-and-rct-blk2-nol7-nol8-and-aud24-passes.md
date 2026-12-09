# 2026-11-22: symptoms from the and, rct, blk2, nol7, nol8 and aud24 passes (doc26)

**Done:** wrote up the rules from and #3819, rct #3820 (with issue #3818 and its comments), blk2 #3822, nol7 #3823,
nol8 #3825 and aud24 #3826 that no symptoms file had, on origin/main c6611453b (all six merged). Claims were checked
against that tree (the tags, RV/ME notes and data rows cited), the passes' result files and PR bodies, #3818's
comments, and libGTASA's DWARF with `llvm-dwarfdump --name`: `bLoadNewBank`'s twelve-entry list (574),
`bAcceptEvent`'s two-value list (EventGroup.cpp:68), `bDoLightEffect`'s const 1 (2147), and `Initialise3D`'s and
`GameInit`'s decl_line at their definitions (224, 424).

New files:

- tools: [a kept form libGTASA's rows or DWARF contradict gets a FAKEMATCH tag unless PC's original plausibly differs](../symptoms/2026-11-22-1800-a-kept-form-that-libgtasas-rows-or-dwarf-contradict-gets-a-fakematch-tag-unless-pcs-original-plausibly-differs.md)
  (rct's rule, its ME/RV notes, aud24's re-trials and GetFadingDirection rewording, and the RV-vs-FAKEMATCH boundary
  question on #3818, left open);
- locals: [PC's bytes rule a DWARF local out only when cl 13 would keep it at every place its scope allows](../symptoms/2026-11-22-1800-pcs-bytes-rule-a-dwarf-local-out-only-when-cl-13-would-keep-it-at-every-place-its-scope-allows.md)
  (nol7's six CRGBA RV notes against nol8's bDoLightEffect tag and rct's m_fSpread);
- locals: [a free function's forward declaration leaves nothing in libGTASA](../symptoms/2026-11-22-1800-a-free-functions-forward-declaration-leaves-nothing-in-libgtasa-so-only-a-call-ahead-of-its-definition-shows-one-existed.md)
  (aud24's #3824 tag on blk2's five Init_overlay declarations).

Extended rather than duplicated:

- 11-20-1531 (an if's last test row, erf2's `&&` split): and's sweep, the brace sub-rule by line gaps (GetEmittedVolume
  braced, CPickups::Update not), the count-fragile block cost (GetWeaponFirstPersonOn, 51a740), and why a `wrap`-only
  join isn't backed;
- 11-16-2352 (a new block renumbers statics): the `&&` split's Heli and cargen renames, and the `$S13` guard row
  that needed a commit of its own;
- 11-22-1543 (named copies, streaming's `level`): nol7's 20 byte-neutral copies and the three byte-changing kinds
  (a float's stack slot, a ternary as an if block, two compared floats), and DoPathSearch's location-less CandidateLink;
- 11-22-1543 (constant locals, nol6's scan): nol8's whole-location-list filter (21 live variables), its 32 locals
  including the fragile units', and the DoPickUpEffects tag;
- 11-21-1657 (an unused local's constant is its initialiser): aud24's empty-range lists (bLoadNewBank);
- 11-21-0444 (cwpredict): blk2's keep set for a function with keys on both sides of an edit (Stats 55a780);
- 11-22-1527 (RWMBR includes): how blk2 replaced the 94 with +5 and +6 from two streams, and aud24's tag on the +6.

**Learned:** the `$S` guard rename was already in 11-16-2352's first line, but not that the guard has its own
config/data row to rename. line-diff's `wrap` blind spot was in 11-16-0051 and 11-15-0427, so and's point (a `wrap`-only
result doesn't back a join) went in as a link. The brief called the byte-neutral copies "in a small function", but
DoPathSearch's four are in a big one, so the file doesn't make size the condition. 11-20-0306's CRGBA tags (#3489)
are the case where PC does store the bytes, which fits the new RV/tag line.

**Decided:** the rct rule and the locals rule went into two files, one for forms and one for what PC's bytes rule
out, linked both ways, each naming #3818's question as open. blk2's payment-replacement rule went into the RWMBR file
with its outcome, so the payment can't be read without aud24's tag.

**Next:** the RV-vs-FAKEMATCH answer on #3818, once given, needs both new files updated and the older RV notes
re-marked. Leads: nol8's 21 live two-value locals, nol7's PreRenderAfterTest/PlantsMgr/TaskGoTo/no-location items, and
and's six join leads (rows to read by hand).
