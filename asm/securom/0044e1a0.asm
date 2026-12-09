; SecuROM's bytes in the slot of ?RemoveInterior@CPathFind@@QAEXI@Z (44e1a0), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 2c2-2c8: SecuROM's bytes after its code, to where cl's code ends
org 02c2h
db 0e9h, 081h, 097h, 0fbh, 0ffh, 0c7h
end
