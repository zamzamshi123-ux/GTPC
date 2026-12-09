; SecuROM's bytes in the slot of ?IsAnyoneParking@CCarCtrl@@SA_NXZ (42c250), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 55-59: SecuROM's bytes after its code, to where cl's code ends
org 055h
db 0ebh, 04ch, 0ech, 049h
end
