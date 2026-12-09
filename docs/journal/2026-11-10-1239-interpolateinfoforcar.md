# CVehicleRecording::InterpolateInfoForCar matches

The draft's 38 bytes were the order of each speed's two multiplies. Writing the getter's division out in the expression
gives the original's order; through `GetSpeedX()` cl multiplies by Interp first, so it's FAKEMATCH #1510. Its unwind
funclet (8379c0) went with it.

Also done this session: a sweep of every Game draft, each file compiled with `/DNONMATCHING` through
`try-func.py <file> --flags /DNONMATCHING`, which records nothing. Apart from CColStore::Shutdown (#1509), the only hits
were drafts known to be symbol-number sensitive (Process_DW_CamManCam, CBulletTraces::AddTrace, CVehicle::ProcessWeapons),
one emitted only for a draft (D3D9GetTransScaleVector), and CRadar's ShowRadarTrace and ShowRadarTraceWithHeight. Those two
match only with NONMATCHING defined: out of their `#ifdef`, compiled without it, ShowRadarTrace's frame is 0x14 bytes
against the original's 0x18. They're left as drafts; what NONMATCHING adds ahead of them (the file's earlier drafts and the
headers' draft-only declarations) is what they'd need.
