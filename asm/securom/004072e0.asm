; SecuROM's bytes in the slot of ?AdvanceCurrentScanCode@CWorld@@SAXXZ (4072e0), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 21-22: SecuROM's bytes after its code, to where cl's code ends
org 021h
db 0ffh
end
