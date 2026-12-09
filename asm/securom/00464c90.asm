; SecuROM's bytes in the slot of ?StartNewScript@CTheScripts@@SAPAVCRunningScript@@PAEG@Z (464c90), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; sequence 1b-20=1b-1d: SecuROM's in place of cl's +1b-+20
org 01bh
db 0ebh, 000h
; tail 89-8c: SecuROM's bytes after its code, to where cl's code ends
org 089h
db 0b7h, 00dh, 04bh
end
