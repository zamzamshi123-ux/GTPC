# 2026-11-18: hd32, 6513a0: precedents for the null arm's zero (notes only)

**Done:** `CTaskUtilityLineUpPedWithCar::ProcessPed` (6513a0, #256) is still a draft, 1 instruction off. I scanned the
matched game functions in the compact exe for zero stores on the path where a just-tested register is 0. I looked for a
precedent of the draft's merged GetPosition/GetRight null arm. I applied the file's own local-variable habits to the
water block, and ran a cl 13 permuter on the body for 20 minutes (2256 variants).

**Learned:**
- On that path, matched code stores a zero dword as an immediate 379 times and as the register 38 times.
- No matched function has the merged null arm (GetPosition's `lea r, [base + 4]` and then a stack store), so matched
  code doesn't show the original's construct for it.
- The file's own habits don't help here:
  - A named position copy, as in GetPositionToOpenCarDoor, is 179 or 281.
  - A `const CVector &` or pointer used in both statements is 28.
  - A GetRight() copy is 178.
- The permuter's best is the draft's 1/1, tied 661 times.

**Decided:** notes only. Nothing is invented.

**Next:** as hd29 and hd31 have it: the water pointer's priority with no code, on the plain getters.
