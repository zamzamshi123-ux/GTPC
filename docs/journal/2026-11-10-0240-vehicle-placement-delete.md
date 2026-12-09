# CVehicle's placement operator delete (#37)

**Done:** `6e2dd0`, labelled `CPool<CVehicle, CHeli>::Delete` and filed under OctTree.cpp, is
`CVehicle::operator delete(void *, int32)`: it takes the pointer on the stack and reads `CPools::ms_pVehiclePool` itself,
where a `CPool` member would take `this` in `ecx`. Android's Vehicle.cpp has it next to the plain one (`6e2d90`), with the
same body, and it matches in Vehicle.cpp.

**Left:** sub_5A78E0, sub_6E2AC0 and sub_6E2E10 in #37, as before.
