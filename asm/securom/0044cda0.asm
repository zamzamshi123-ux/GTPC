; SecuROM's bytes in the slot of ?AddCounter@COnscreenTimer@@QAEXIGPADG@Z (44cda0), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; sequence 20-22=20-25: SecuROM's in place of cl's +20-+22
org 020h
db 068h, 00ah, 000h, 000h, 000h
end
