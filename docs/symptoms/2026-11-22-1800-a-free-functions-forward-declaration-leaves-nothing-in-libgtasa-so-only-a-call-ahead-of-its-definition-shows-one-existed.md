# A free function's forward declaration leaves nothing in libGTASA, so only a call ahead of its definition shows one existed

Family: locals

**Symptom:** a count payment
([11-19-2311](2026-11-19-2311-a-count-payment-is-a-declaration-libgtasas-dwarf-has-and-no-libgtasa-unit-defines.md))
uses Android's forward declarations of a file's own free functions, and the question is whether libGTASA backs them.
blk2 (#3822) paid for Init_overlay.cpp with five of them, Android's Init_overlay.cpp:159-163: `Initialise3D`,
`GameInit`, `ValidateVersion`, `DoHaspChecks` and `ReadPlayerCoordsFile` (+6 symbols).

**Try:** don't count one as backed. libGTASA's DWARF has no declaration DIE for a free function. Its subprogram's
`DW_AT_decl_line` is the definition's (`_Z12Initialise3DPv` 224, `_Z8GameInitv` 424, then 458, 646 and 1106), and a
declaration has no row. Unlike a class member declared in a header (cheat.h's three DWARF-only declarations, backed
at 240, 258 and 325), nothing records where or whether a prototype was written. The one trace is a call that comes
before the definition in the same file: the original must have declared the function somewhere first, though not
where. In Init_overlay.cpp that holds for `CameraCreate`, `LightsCreate` and `InitModelIndices` (declared at 156-158,
called at 256, 281 and 393, defined at 601, 624 and 2017), so those declarations stay untagged. Each of the five is
defined before its first use, so aud24 (#3826) tagged them `FAKEMATCH (#3824)` (Init_overlay.cpp:171-182 (at 6621b8cec)), a comment
only, as the build needs the payment
([11-22-1527](2026-11-22-1527-androids-rwmbr-renderware-includes-are-mobiles-source-build-so-theyre-no-backed-count-payment-for-pc.md)).

pay14 (#3833) closed #3824. It removed the five declarations and their tag (-6) and paid with DWARF-only member
declarations in headers that, of the fragile units, only Init_overlay reads
([11-19-2311](2026-11-19-2311-a-count-payment-is-a-declaration-libgtasas-dwarf-has-and-no-libgtasa-unit-defines.md)).
Init_overlay.cpp now defines `Initialise3D` at :172 with no prototype ahead of it.

The same test works the other way, as a payment. A prototype that Android lacks and that no call before the definition
needs is unbacked, so removing it is a backed negative payment of 1 plus its parameters. c51 (#4076) removed
Camera.cpp's `WellBufferMe` prototype for -7, one plus six parameters. Android defines the function with no prototype
ahead of it (its line 753), and ours is defined at Camera.cpp:716 with its first call at Camera.cpp:2952. That paid for
WeaponInfo.h's IsThrowWeapon body in Camera.cpp; see [11-24-1405 (window
math)](2026-11-24-1405-two-fragile-functions-whose-keys-move-together-can-want-disjoint-windows-so-write-each-window-as-a-range-of-one-keys-number-and-solve-for-the-payment.md).
