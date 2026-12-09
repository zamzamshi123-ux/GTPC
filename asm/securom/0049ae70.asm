; SecuROM's bytes in the slot of ?FindSection@CShopping@@CA_NHPBD@Z (49ae70), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 9c-9d: SecuROM's bytes after its code, to where cl's code ends
org 09ch
db 0afh
end
