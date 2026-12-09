; SecuROM's bytes in the slot of ?CdStreamSync@@YAHH@Z (406460), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; sequence 50-52=50-55: SecuROM's in place of cl's +50-+52
org 050h
db 068h, 001h, 000h, 000h, 000h
; sequence 6e-70=71-73: SecuROM's in place of cl's +6e-+70
org 071h
db 031h, 0c0h
end
