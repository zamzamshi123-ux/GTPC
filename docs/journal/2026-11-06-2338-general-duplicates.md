# 2026-11-06: CGeneral's random functions declared once

**Done**: `main` stopped compiling at 848317c2: #530 and #539 each added `GetRandomNumber16`, `GetRandomNumber` and
`GetRandomNumberInRange` to `src/Game/Core/General.h`, and each passed `verify` without the other. Removed the copy #530
added. Its `min + (num * (max - min))` and the other's `min - (num * (min - max))` both give the matched bytes in
`InteriorBedroom.cpp`, as the build shows, so the one from this binary stays.

**Learned**: two pull requests that add the same header lines at different places merge cleanly and fail together.
