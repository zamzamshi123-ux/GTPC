; SecuROM's bytes in the slot of ?Empty@?$CPool@VCStuntJump@@V1@@@QAEXXZ (49c9a0), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 30-34: SecuROM's bytes after its code, to where cl's code ends
org 030h
db 0f6h, 0ffh, 068h, 07ch
end
