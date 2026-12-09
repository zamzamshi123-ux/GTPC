; SecuROM's bytes in the slot of ?InitialiseAllConnectLodObjects@CTheScripts@@SAXXZ (470960), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 1b-1c: SecuROM's bytes after its code, to where cl's code ends
org 01bh
db 0c3h
end
