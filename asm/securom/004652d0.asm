; SecuROM's bytes in the slot of ?CheckIfCollisionHasLoadedForMissionObjects@CMissionCleanup@@QAEXXZ (4652d0), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 1d0-1d4: SecuROM's bytes after its code, to where cl's code ends
org 01d0h
db 0b5h, 0b7h, 0f9h, 0ffh
end
