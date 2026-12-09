; SecuROM's bytes in the slot of ??0CDecisionMaker@@QAE@XZ (4650a0), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 36-37: SecuROM's bytes after its code, to where cl's code ends
org 036h
db 09dh
end
