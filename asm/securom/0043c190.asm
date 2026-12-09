; SecuROM's bytes in the slot of ?Update@CConversationForPed@@QAEXXZ (43c190), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; sequence 154-156=153-158: SecuROM's in place of cl's +154-+156
org 0153h
db 068h, 000h, 000h, 000h, 000h
; sequence 253-255=255-25a: SecuROM's in place of cl's +253-+255
org 0255h
db 068h, 003h, 000h, 000h, 000h
end
