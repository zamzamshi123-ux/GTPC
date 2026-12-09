# `if (x) return TRUE; return FALSE;` in a switch case is a select under cl, even where another case returns TRUE

Family: flow

**Symptom:** the original ends a switch case with a branch on a result, `test edi, edi; jne` to the TRUE exit another
case already has, then its own FALSE exit. Ours writes the case's end as two returns and gets `xor eax, eax; test edi,
edi; setne al` instead. `D3D9RasterClearGeneric` (4caea0, d3d9raster.c, #2726), the palette case after
`_rwD3D9RasterUnlock`.

**Try:** the TRUE path has to be a jump to a tail that already exists, not a return. cl turns a test whose two arms
return TRUE and FALSE into a select even here
([11-20-0714](2026-11-20-0714-cl-13-gives-the-same-bytes-for-a-returned-comparison-and-if-return-true-false.md),
[11-20-1028](2026-11-20-1028-a-returned-selects-base-constant-is-the-value-written-second.md)), where another case's
TRUE exit is there to share. rtg measured the spellings on main 6b7f34e14, each in place of the goto ours has:

| the case's end | try-func |
|-|-|
| `if (result) goto done; return FALSE;` (`done: return TRUE;` in the zbuffer case) | matches |
| `if (result) return TRUE; return FALSE;` | 82 bytes off from +18, a select |
| `if (!result) return FALSE; return TRUE;` | the same 82, the same select |
| `return result;` | 278 off from +18 |
| `if (result) break; return FALSE;` | 218 off from +166 ([the break copy](2026-11-20-1324-a-break-that-adds-a-tail-copy-re-pairs-other-paths-cross-jumps.md)) |
| `if (!result) return FALSE; break;` | 356 off from +18 |

So the goto (tagged FAKEMATCH #2726, there being no text, rows or DWARF for PC's D3D9 code) is still the only form
found that gives the branch. Elsewhere, where Android's text or libGTASA's rows show a shared exit (a label, or a block
the cases fall into), that is the form to try.
