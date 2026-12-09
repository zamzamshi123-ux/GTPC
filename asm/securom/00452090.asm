; SecuROM's bytes in the slot of ?Find2NodesForCarCreation@CPathFind@@QAEXVCVector@@PAVCNodeAddress@@1_N@Z (452090), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail be-c1: SecuROM's bytes after its code, to where cl's code ends
org 0beh
db 0e2h, 0fah, 0ffh
end
