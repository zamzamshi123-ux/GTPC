; SecuROM's bytes in the slot of ?HasCarStoppedBecauseOfLight@CAutomobile@@QBE_NXZ (44d520), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 25d-262: SecuROM's bytes after its code, to where cl's code ends
org 025dh
db 0e9h, 0e0h, 0a2h, 0fbh, 0ffh
end
