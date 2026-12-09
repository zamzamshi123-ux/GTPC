; SecuROM's bytes in the slot of ?IsEntityWithinSearchLight@CTheScripts@@SAEHPAVCEntity@@@Z (493900), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 5a-5b: SecuROM's bytes after its code, to where cl's code ends
org 05ah
db 000h
end
