; SecuROM's bytes in the slot of ?ThisNodeWillLeadIntoADeadEnd@CPathFind@@QAE_NPAVCPathNode@@0@Z (44d310), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 98-99: SecuROM's bytes after its code, to where cl's code ends
org 098h
db 0ffh
end
