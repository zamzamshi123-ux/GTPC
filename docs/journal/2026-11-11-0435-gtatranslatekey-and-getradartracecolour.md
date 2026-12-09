# 2026-11-11: gtaTranslateKey and CRadar::GetRadarTraceColour

**Done.** Two drafts that only differed in which shared return block the others jump to now match:
`gtaTranslateKey` (747820, #335) with its last test written as `if (*ck == rsNULL) return false;`, and
`CRadar::GetRadarTraceColour` (584770, #184) with Android's `default: return nColourIndex;` and case 7's test for
`bFriend` the other way round.

**Learned.** docs/symptoms/2026-11-11-0435-a-merged-return-follows-the-ifs-polarity.md.

**Next.** `DrawBackground` (57b750) and `MainWndProc`'s WM_DEVICECHANGE returns also come down to shared tails, but
with register differences besides.
