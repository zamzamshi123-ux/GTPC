; SecuROM's bytes in the slot of ?GetNextSection@CShopping@@CAPBDH@Z (49af10), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; sequence 58-58=58-5b: SecuROM's in place of cl's +58-+58
org 058h
db 0c1h, 0edh, 000h
end
