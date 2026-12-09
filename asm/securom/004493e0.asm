; SecuROM's bytes in the slot of ?IsAnyOtherPedTouchingGarage@CGarage@@QAE_NPAVCPed@@@Z (4493e0), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 107-10b: SecuROM's bytes after its code, to where cl's code ends
org 0107h
db 010h, 0bdh, 0fbh, 0ffh
end
