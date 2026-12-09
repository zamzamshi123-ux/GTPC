# An out-of-line CVector operator call shows this binary's overload, whatever libGTASA inlined

Family: calls

**Symptom:** libGTASA's DWARF inlines one `CVector` `operator*` overload at a line (`operator*(float, const CVector &)`,
`_ZmlfRK7CVector`, or `operator*(const CVector &, float)`, `_ZmlRK7CVectorf`, which calls the first), and our text
uses the other. Where cl inlines both, either spelling can be exact: `FxEmitterBP_c::Render` (4a2c40) matches with
`vecPos - step * CVector(m_vel)` and with libGTASA's `vecPos - CVector(m_vel) * step` (732), as `CTaskSimpleJetPack::
ProcessControlInput` (67e7b0) does with `*= 1.0f / Max(...)` and libGTASA's `/= Max(...)` (3843).

**Try:** take libGTASA's overload where it's exact, but where cl calls the operator out of line the call target is the
evidence: `CPed::KillPedWithCar` (5f0360) calls `operator*(const CVector &, float)` (40fec0) for `vecTrainMove * dot`,
where libGTASA inlines `operator*(float, const CVector &)` at 746 (Android's `Dot * vecTrainMove` calls 40fe90 and is
27 bytes off), so this binary's text differs there and needs no tag (inlop).
