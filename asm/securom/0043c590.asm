; SecuROM's bytes in the slot of ?Update@CConversations@@SAXXZ (43c590), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; sequence b-d=b-10: SecuROM's in place of cl's +b-+d
org 0bh
db 068h, 000h, 000h, 000h, 000h
; sequence 1b-1b=1e-20: SecuROM's in place of cl's +1b-+1b
org 01eh
db 08bh, 0f6h
end
