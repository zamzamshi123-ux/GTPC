; SecuROM's bytes in the slot of ?CountCarsWithCenterPointWithinGarage@CGarage@@QAEHPAVCEntity@@@Z (4495f0), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 8e-92: SecuROM's bytes after its code, to where cl's code ends
org 08eh
db 08eh, 0fbh, 0ffh, 076h
end
