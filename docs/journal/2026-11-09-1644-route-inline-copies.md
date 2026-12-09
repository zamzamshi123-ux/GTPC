# 2026-11-09: Route.cpp's 21 inline copies (#19)

**Done:** the 21 functions #19 lists after `CTempColModels::Shutdown` (`sub_41B400` to `sub_41B780`) are template and
inline copies Route.cpp already emits, and all match, recorded under Route.cpp with no new source:
`CPools::GetPointRoutePool`, `GetPatrolRoutePool` and `GetNodeRoutePool` (41b400-41b420); for `CPool<CPointRoute>`,
`CPool<CPatrolRoute>` and `CPool<CNodeRoute>` in turn, `GetIsFree`, `GetReference`, `SetIsFree` and `SetReference`
(41b430-41b590), `New` (41b5b0, 41b660, 41b710) and `Delete` (41b620, 41b6d0, 41b780). That finishes #19.

**Decided:** the three pools' copies of the four flag accessors are byte-identical, so the bytes can't say which pool each
belongs to. They're assigned in the order the pool getters, `New` and `Delete` show (point, patrol, node).
