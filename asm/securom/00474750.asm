; SecuROM's bytes in the slot of ?AddToListOfSpecialAnimGroupsAttachedToCharModels@CTheScripts@@SAXHPAD@Z (474750), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail ab-b0: SecuROM's bytes after its code, to where cl's code ends
org 0abh
db 0e9h, 0e1h, 0e7h, 0f8h, 0ffh
end
