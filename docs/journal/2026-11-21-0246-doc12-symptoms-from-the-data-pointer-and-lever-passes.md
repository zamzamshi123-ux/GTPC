# 2026-11-21: symptoms from the data, pointer-path and lever passes (doc12)

**Done:** went through the rules written down since doc11 (#3649): datC #3645 (open), datU #3646, ptr #3650, datD
#3651, lev #3652 and datE #3654. datU, datD and datE wrote journal entries with their sections' details, so
those are cited, not repeated, and datE's re-check of protCheck.cpp stays in its own edit of
[11-21-0057](../symptoms/2026-11-21-0057-protchecks-header-constants-come-out-in-the-originals-order-only-without-the-precompiled-header.md).

New files:

- data: [an alias row sending a file's own constant elsewhere marks a form PC doesn't have](../symptoms/2026-11-21-0236-an-alias-row-that-sends-a-files-own-constant-to-another-address-marks-a-source-form-pc-doesnt-have.md) (datD),
  [a 4-byte gap ahead of an 8-aligned array says where its section can start](../symptoms/2026-11-21-0237-a-4-byte-gap-ahead-of-an-8-aligned-array-says-where-its-section-can-start.md) (datE),
  [a `.data` run's trailing zeros can be the next object's alignment](../symptoms/2026-11-21-0237-a-data-runs-trailing-zeros-can-be-the-next-objects-alignment-padding.md) (datE);
- tools: [data-map's `readers` owner is a reader, not the definer](../symptoms/2026-11-21-0238-data-maps-readers-owner-is-the-unit-that-reads-an-address-not-the-one-that-defines-it.md) (datU, datD),
  [a uniform +1 in a case body is the case's indent](../symptoms/2026-11-21-0240-a-uniform-plus-1-before-the-code-in-a-case-body-is-the-originals-deeper-case-indent.md) (ptr),
  [re-test count levers in pairs and sets](../symptoms/2026-11-21-0242-re-test-a-tags-count-levers-together-as-two-that-each-still-differ-alone-can-match-as-a-pair.md) (lev),
  [an empty "precompiled header didn't compile" can be another wine's server](../symptoms/2026-11-21-0243-the-precompiled-header-didnt-compile-with-no-output-can-be-another-wines-server-on-the-prefix.md) (ptr).

Extended rather than duplicated:
- 11-20-2142: `.data` is in definition order, not reversed like `.bss` under the precompiled header (datC's text.cpp
  tables).
- 11-21-0120: an empty inline constructor (`CColPoint() {}`) folds the same way, and World.cpp's two arrays follow its
  dynamically initialised statics (datU).
- 11-20-2353: a respelled pointer's shift adds up along the line (ptr's ComputeDamageResponse, +6 then +12).
- 11-20-2153: RetAxes fitted one main and failed three data merges later (lev).

**Learned:** two of the rules are about telling a real difference from layout: a column shift that doesn't grow is
indentation or spacing, and zeros or a gap next to an aligned object are padding. Both come down to checking the
neutral case (a pointer-free statement, the next section's alignment) before reading the difference as source.

**Next:** datE's protCheck re-check leaves the 0x10 bytes at c8cdbc and the constants' order under `/Yu` open; the
Main.cpp `.bss` needs an owner for b72c78-b72c88 before it can be placed.
