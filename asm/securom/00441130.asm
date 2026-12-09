; SecuROM's bytes in the slot of ?SetMoveSpeed@CPhysical@@QAEXMMM@Z (441130), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 36-38: SecuROM's bytes after its code, to where cl's code ends
org 036h
db 0ffh, 03eh
end
