; SecuROM's bytes in the slot of ?These2NodesAreAdjacent@CPathFind@@QAE_NVCNodeAddress@@0@Z (44d230), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 60-61: SecuROM's bytes after its code, to where cl's code ends
org 060h
db 087h
end
