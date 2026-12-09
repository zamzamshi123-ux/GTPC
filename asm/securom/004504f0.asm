; SecuROM's bytes in the slot of ?CountNeighboursToBeSwitchedOff@CPathFind@@QAEHPAVCPathNode@@@Z (4504f0), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 6c-70: SecuROM's bytes after its code, to where cl's code ends
org 06ch
db 0ebh, 01bh, 089h, 09dh
end
