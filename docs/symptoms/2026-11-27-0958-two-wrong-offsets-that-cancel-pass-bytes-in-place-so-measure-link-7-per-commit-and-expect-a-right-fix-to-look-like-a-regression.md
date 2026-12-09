# Two wrong offsets that cancel pass bytes in place, so measure LINK 7 per commit and expect a right fix to look like a regression

Family: tools

**Symptom:** a change that puts one object's `.rdata` or `.text` in the original's order makes LINK 7's bytes in
place fall by most of the section. #4190 (inc) took `.rdata` from 87.55% to 23.73% (0x3efe6 → 0x1112f) and `.rdata`
objects at the original's address from 271 to 135, with no new symbol and no new COMDAT. And rdl's census found that
putting EventHandler.obj's `.rdata` in the original's order alone would take today's 89.58% to 24.44%.

**Try:** look for an offset elsewhere that the change exposed, before calling it a regression.

- **#4190** (lrs, #3736 [7212999632](https://github.com/Almamu/gtasa-pc-matching/issues/3736#issuecomment-7212999632)).
  Ped.obj's `.rdata` lost a +8 surplus, which was a real improvement: `__real@3f7f0000` came to its original 86c2f4.
  The surplus had been cancelling a -8 gap at 86cd40, `??_7CEntityScanner@@6B@`, which LINK placed 0x3cc too early
  because another object emitted it. With the surplus gone, everything from 86cd44 sat -8 off (-0x10 from d3dx9shader's
  strings at 8755d8, by alignment). #4194 (vtb) fixed the second error by putting CEntityScanner's constructor out of
  line, and `.rdata` went to 87.86%
  ([11-26-1438](2026-11-26-1438-cl-13-writes-a-vtable-next-to-the-first-function-that-stores-it-so-an-in-class-constructor-can-misplace-a-whole-rdata-run.md)).
- **EventHandler and AEWeather** (rdl, #3736 7214809565): EventHandler.obj's late LeaderExitedCarAsDriver copy gives
  a +8 band over 47 objects, and AEWeatherAudioEntity.obj's literal order gives -4 from 862e2c on. Fixing the first
  alone drops `.rdata` to 24.44%; fixing both gives 99.32%
  ([11-27-0958](2026-11-27-0958-cl-13-writes-a-units-file-scope-data-in-reverse-definition-order-and-a-functions-literals-with-the-function-so-rdata-order-is-evidence-for-emission-order.md)).
  AEWeather's AddAudioEvent is an own hold of the original's with no lever, so both have to land together or not at
  all.
- **Measure each commit, not a range.** lrs built every merged squash commit from #4154 to #4229 in order
  (`build.py`, then `link7.py --compare`; scratch `fm/lrs/series.sh`, `table.py --drops`) and listed every metric that
  fell. Over the range `.text` went 80.78% → 89.82%, `.rdata` 23.67% → 89.57%, own functions out of place 87 in 45
  objects → 21 in 14, drift points 2,029 → 1,668. Only five PRs lowered anything:

| PR | what fell | cause | status |
|-|-|-|-|
| #4157 | `.text` -0xcf bytes, drift +1 | CustomCarEnvMapPipeline.obj's copy order moved with a header change | resolved by #4179 |
| #4190 | `.rdata` 87.55% → 23.73% | the cancelling pair above | resolved by #4194 |
| #4197 | `.text` -0xa bytes | CarFXRenderer's copies to Set, Get, GetDirtMaterial; Set ahead of Get is the original's, and the 16 bytes Set had in place were chance | disclosed; GetDirtMaterial first came with #4239 |
| #4221 | `.text` 89.82% → 19.75% | DebugLine3D's empty inline's copy ([11-27-0612](2026-11-27-0612-a-called-empty-inline-is-never-byte-neutral-in-cl-13-as-it-leaves-a-copy-the-original-may-lack-so-gate-inline-changes-on-link7s-text-bytes-and-objects-at-address.md)) | the one wrong form; fixed by #4228 |
| #4224 | objects at the original's address 279 → 278 (`.rdata`), 349 → 348 (`.data`+`.bss`) | two asm objects removed: the denominator | not a regression |

Bytes in place are cumulative
([11-26-1438](2026-11-26-1438-link7s-bytes-in-place-are-cumulative-so-two-wrong-sizes-can-cancel-and-the-object-count-is-the-honest-measure.md)),
so a fall can be a correct fix exposing an older error, and a rise can be two errors lining up. To tell them apart,
find the first address that's off after the change and what's at it (`mapdiff.py` in `fm/lrs/` compares two LINK
maps), and check the object counts beside the bytes: #4190's fall was in "at the original's address", while "laid
out as the original's" went up, 306 → 307 of 333.
