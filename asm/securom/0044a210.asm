; SecuROM's bytes in the slot of ?CountCarsInHideoutGarage@CGarages@@SAHE@Z (44a210), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 2f-30: SecuROM's bytes after its code, to where cl's code ends
org 02fh
db 009h
end
