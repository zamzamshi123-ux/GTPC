; SecuROM's bytes in the slot of ?Clear@CConversations@@SAXXZ (43a7b0), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 55-5a: SecuROM's bytes after its code, to where cl's code ends
org 055h
db 004h, 0c3h, 0fch, 0ffh, 098h
end
