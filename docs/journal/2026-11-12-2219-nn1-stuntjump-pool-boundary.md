# 2026-11-12: nn1, the CStuntJump pool's deleting destructor boundary (49caaf to 49cab0)

**Done:** the slot `sub_49CAAF` (49caaf, 97 bytes) started with the junk byte (`push ecx`, 51h) SecuROM's reassembled
`CStuntJumpManager::Init` left at its end (symptom 2026-11-12-2155). The byte now ends Init's asm (`db 051h`), Init's
row is 96 bytes in `functions.csv` and its `config/matched` row, and the slot is `sub_49CAB0` (49cab0, 96 bytes), with its
asm file renamed and `config/link.txt` changed to match. The link's layout and bytes are the same. No tool changed.

stuntjump.cpp already emitted `??_G?$CPool@VCStuntJump@@V1@@@QAEPAXI@Z` with the original's bytes, so it was accepted
with no source change.

**Side effect:** Init (dual) was refused by `make-patch.py` because cl's code is 96 bytes against a 95-byte slot. With
the slot at 96 it fits, so the patched exe now has 178 of 178 dual functions from `src/`, and `config/dual-patch.csv`
and `config/gta_sa_patched.sha256` are regenerated.

**Next:** nothing left at this boundary.
