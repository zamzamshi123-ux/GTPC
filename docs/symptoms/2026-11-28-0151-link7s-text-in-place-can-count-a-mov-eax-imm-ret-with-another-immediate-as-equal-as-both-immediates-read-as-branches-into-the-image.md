# link7's `.text` in place can count a `mov eax, imm; ret` with another immediate as equal, as both immediates read as branches into the image

Family: tools

**Symptom:** a PR that moves no code of its own lowers `link7.py --compare`'s `.text` bytes in place by a few bytes,
and a per-input comparison of the two images shows one tiny input going from in place to off, though it was never at
its own address. #4294 (ehs2) took `.text` from 0x3f7d4e to 0x3f7d48 (-6). aud120 built the per-input `.text` table on
both sides (#3750 [7231774111](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7231774111);
`tsec.py` with `SEC=.text`). Of 23,891 inputs, exactly one changed status: 4b89c0,
`CTaskComplexCarDriveMissionFleeScene::GetTaskType`, 6 bytes, from ok to off. Its run sat -0x610 off before and
-0x600 after, so it was never at its address. Before #4294, LINK 7 had put
`CEventLeaderExitedCarAsDriver::GetEventType` at 4b89c0:

```text
ours      b8 37 00 00 00 c3     mov eax, 37h  ; ret
original  b8 d6 02 00 00 c3     mov eax, 2d6h ; ret
```

The bytes differ, but the measure counted them as in place.

**Try:** read a small drop like this as the measure's tolerance, not as a lost match, and check the input's bytes
before calling it a regression. `pointer_or_equal` (tools/link7.py) lets a run of bytes differ where four of them read
as a pointer in both images, either as an address in the image or as a rel32 branch to one. It tries each 4-byte
window over the first differing byte. At 4b89c1 the windows are `37 00 00 00` and `d6 02 00 00`. As branches from
4b89c5 they reach 4b89fc and 4b8c9b, both in the image, so the run passes. Any `mov reg, imm32`, `push imm32` or
`cmp reg, imm32` with a small immediate, a few hundred or a few thousand, reads that way, and these getters
(`mov eax, <type>; ret`) are common in the event and task headers' copies. So:

- `.text` in place can be a few bytes high wherever two type getters line up by chance. #4294's -6 was such a
  coincidence going away, and aud120 confirmed no real match was lost.
- A drop or a rise of a handful of bytes, with no code moved, is worth a per-input diff before anything else. ehs2
  and aud120 both did that (`fm/ehs2/tsec-*-real.tsv`, `fm/aud120/kit/tsec.py`).
- tools/ is the maintainer's. A stricter rule, one that takes a branch target only for an opcode that branches, is a
  question for them, not a change here.
