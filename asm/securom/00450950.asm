; SecuROM's bytes in the slot of ?Shutdown@CPathFind@@QAEXXZ (450950), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 4d-4e: SecuROM's bytes after its code, to where cl's code ends
org 04dh
db 0e1h
end
