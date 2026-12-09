; SecuROM's bytes in the slot of ?StreamPedsIntoRandomSlots@CStreaming@@SAXPAH@Z (40bda0), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail ba-bb: SecuROM's bytes after its code, to where cl's code ends
org 0bah
db 0a7h
end
