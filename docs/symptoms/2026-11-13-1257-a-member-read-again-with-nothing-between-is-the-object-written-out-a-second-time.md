# A member read again with nothing between is the object written out a second time

Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-14.

Family: locals

**Symptom:** `CVector TargetCoors = pVehicle->GetPosition(); float TargetOrientation = pVehicle->GetHeading() -
HALFPI;`. The original selects the position's pointer the usual way (`mov eax, [ebx+14h] / test / je / add eax, 30h /
jmp / lea eax, [ebx+4]`), copies it, and then loads `[ebx+14h]` a second time for GetHeading, with only the copy's
stores to a local in between. cl keeps the matrix pointer in a register for both and picks the position's pointer with
`lea eax, [ecx+30h] / jne`, which leaves the vehicle's owner in another register too.
`CCam::Process_Cam_TwoPlayer_InCarAndShooting` (519810), 20 instructions; earlier passes tried the copy and
GetPosition every way (if/else, helpers, const, declared then assigned, the heading first).

**Try:** leave GetPosition and the copy alone and write one of the two objects out again:
`CVector TargetCoors = CWorld::Players[0].pPed->m_pMyVehicle->GetPosition();`, with `pVehicle` (declared from the same
expression the line before) for the heading, or the other way round. cl gives the chain's value the same register as
pVehicle (so the asm shows `ebx` for both and nothing looks different), but the two `m_pMat` reads are no longer one
expression to it, and it reads the member twice. With that the function matched in Android's form otherwise: its plain
`pVehicle` declaration, its `pVehicle->pDriver == CWorld::Players[0].pPed`, its function-level TempSource. The draft's
extra `pPlayer0` local and the block round TempSource, both there for a symbol count and the frame, went. So when the
original reloads a member through a register it already had, and no store or call explains it, look for the place
where Android's source (or the neighbouring line) spells the object's expression out in full.
