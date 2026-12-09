; SecuROM's bytes in the slot of ?ShutDown@CVehicleRecording@@SAXXZ (459400), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 3c-40: SecuROM's bytes after its code, to where cl's code ends
org 03ch
db 0dfh, 0c4h, 0fah, 0ffh
end
