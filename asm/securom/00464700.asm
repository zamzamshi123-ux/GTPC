; SecuROM's bytes in the slot of ?GetIndexOfGlobalVariable@CRunningScript@@QAEGXZ (464700), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 8b-8c: SecuROM's bytes after its code, to where cl's code ends
org 08bh
db 0e4h
end
