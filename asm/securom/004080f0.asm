; SecuROM's bytes in the slot of ?RemoveCarModel@CStreaming@@SAXH@Z (4080f0), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 59-5a: SecuROM's bytes after its code, to where cl's code ends
org 059h
db 024h
end
