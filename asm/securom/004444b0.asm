; SecuROM's bytes in the slot of ?ClearTheStreets@CGangWars@@SAXXZ (4444b0), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 77-7b: SecuROM's bytes after its code, to where cl's code ends
org 077h
db 02ah, 0fch, 0ffh, 00eh
end
