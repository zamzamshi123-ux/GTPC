# Near-miss drafts: Renderer, Collision, FrontEnd, TimeCycle

A sweep over the closest drafts of Collision, Sprite, glass, font, MenuSystem, TimeCycle, occlusion, fluff, specialfx,
CustomRoadsignMgr and streaming, plus `CBirds::Render`.

Matched, each with parentheses round arithmetic: `CBirds::Render` (712810), `CMenuSystem::DisplayGridMenu` (5816e0),
`CCheckpoints::PlaceMarker` (722c40) and `CEscalator::Update` (717d30). `CCheckpoints::Update` (7229c0) went from 4 bytes
to 2 with parentheses round `m_pointDir.z`'s sum; y keeps the same swap whatever the three components' forms.

Two greedy searches ran over every draft: c181's `pg.py` (call arguments, single-line assignments, removing groupings)
and a new `pg2.py` (whole right-hand sides including multi-line ones, comparison sides, product terms). Nothing else
moved: `ProcessColModels`' remaining bytes are four base/index swaps (identical in the cracked exe) and the 0.35f load
order; the two Sprite drafts keep their one movzx/fmul swap; `DeleteRwObjectsBehindCamera` keeps its three rotated
slots through declaration shapes and probes; `RenderString`, `SphereCastVersusVsPoly`, `CarWindscreenShatters`,
`CreateRoadsignAtomicA`, `ProcessOneOccluder` and `CalcColoursForPoint` didn't move either. Each draft's comment lists
what was tried.

pg.py's unwrap step can drop parentheses that change precedence (another agent saw `(x & m) == 0` lose them): no unwrap
was kept here, and every kept change was checked by hand.
