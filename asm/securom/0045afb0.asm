; SecuROM's bytes in the slot of ?SetTurnSpeed@CPhysical@@QAEXMMM@Z (45afb0), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 36-38: SecuROM's bytes after its code, to where cl's code ends
org 036h
db 0b1h, 06bh
end
