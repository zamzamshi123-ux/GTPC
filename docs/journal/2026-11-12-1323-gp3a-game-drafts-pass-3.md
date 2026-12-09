# 2026-11-12: Game near-miss drafts, pass 3 (statement-level variants, odd ranks)

**Done:** the odd ranks of the 60 closest game (cl 13) drafts of 40-1500 bytes outside units our open PRs touch (30
drafts; gp3b took the even ranks). Each went through an in-place statement-level variant search
(`/home/owner/.cache/gtasa-pc/helpers/gp3a/sv.py`: adjacent swaps, sinks and hoists, return/break, tail-merge shapes,
if/else arm swaps, `T x; x = e;` temporaries, case splits, call brackets per callee, accessor subsets, valued-local
probes; scored by nd.py's normalised count plus try-func's data lines), then hand variants where the diff suggested one.
Matched BreakObject_c::Render (59e480, the alpha clamp's form) and CTaskComplexFollowPatrolRoute::CreateFirstSubTask
(670e20, a reset hoisted out of its if). CCarEnterExit::GetNearestCarPassengerDoor (650bb0) went from 855 to 55 bytes
with the back left seat test written like the back right's. Every other draft's comment now says what was tried.

**Learned:** the batch-compile trick of the RenderWare passes (renamed copies in one compile) doesn't carry over to C++
member functions; compiling each variant in place costs ~2 s and was enough. Statement order rarely matters to cl 13
(its scheduler reorders independent statements); the shapes that did matter were where a store sits relative to an
`if` (670e20) and how a test is written (650bb0, 59e480). See the three symptom files of this time.

**Next:** CTaskSimpleCarDrive::ProcessArmBopping (642ae0) is 52 instructions off on current main where its comment
describes 16; GetCameraAvoidVehicle (63a690) and CCheckpoints::Update (7229c0) are 2 bytes and resisted every shape tried.
