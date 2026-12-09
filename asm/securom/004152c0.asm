; SecuROM's bytes in the slot of ?IsThisVehicleSittingOnMe@CCollision@@SA_NPAVCVehicle@@0@Z (4152c0), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 52-53: SecuROM's bytes after its code, to where cl's code ends
org 052h
db 096h
end
