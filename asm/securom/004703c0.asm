; SecuROM's bytes in the slot of ?UseSwitchJumpTable@CTheScripts@@SAXPAH@Z (4703c0), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail bc-bd: SecuROM's bytes after its code, to where cl's code ends
org 0bch
db 0ffh
end
