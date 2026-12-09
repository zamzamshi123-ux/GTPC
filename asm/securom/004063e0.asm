; SecuROM's bytes in the slot of ?CdStreamGetStatus@@YAHH@Z (4063e0), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; sequence 53-55=53-58: SecuROM's in place of cl's +53-+55
org 053h
db 068h, 001h, 000h, 000h, 000h
end
