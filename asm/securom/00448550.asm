; SecuROM's bytes in the slot of ?RestoreCarsForThisHideOut@CGarage@@QAE_NPAVCStoredCar@@@Z (448550), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 68-69: SecuROM's bytes after its code, to where cl's code ends
org 068h
db 002h
end
