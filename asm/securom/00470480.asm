; SecuROM's bytes in the slot of ?Initialise@CScriptResourceManager@@QAEXXZ (470480), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 20-24: SecuROM's bytes after its code, to where cl's code ends
org 020h
db 0c4h, 04dh, 0f9h, 0ffh
end
