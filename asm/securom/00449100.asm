; SecuROM's bytes in the slot of ?IsAnyOtherCarTouchingGarage@CGarage@@QAE_NPAVCVehicle@@@Z (449100), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 117-11c: SecuROM's bytes after its code, to where cl's code ends
org 0117h
db 07ch, 09dh, 0fbh, 0ffh, 0aah
end
