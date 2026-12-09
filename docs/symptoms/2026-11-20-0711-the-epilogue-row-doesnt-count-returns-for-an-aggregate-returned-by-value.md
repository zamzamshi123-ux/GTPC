# The epilogue row doesn't count returns for an aggregate returned by value

Family: flow

**Symptom:** a function returning a struct or class by value (a `CVector`) has its epilogue row on
the closing brace in libGTASA, which by [11-19-1233](2026-11-19-1233-a-ret-row-at-the-closing-brace-is-a-return-per-path-a-return-var-has-a-row-of-its-own.md) would mean a return per path, while Android's text has a single
`return Result;`.

**Try:** don't read the return count off that row. With an aggregate return (`sret`, often NRVO) r15c put the epilogue on
the brace for a single return in the case tried: epi (#3559) spliced Android's single `return Result;` of
`CCover::FindVectorFromDir` into its file, and the epilogue came out on the closing brace, as libGTASA has it. The rule holds for scalar and
pointer returns (the splices of GetDistanceAttenuation, CreateRopeForSwatPed, GermanGame, IsCCPCPipelineAttached and
RenderAtomicWithAlphaCB all behaved as it says). Several of the candidates epi's scan found and left untried are
aggregate returns.
