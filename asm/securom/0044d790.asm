; SecuROM's bytes in the slot of ?TestCrossesRoad@CPathFind@@QAE_NVCNodeAddress@@0@Z (44d790), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 95-99: SecuROM's bytes after its code, to where cl's code ends
org 095h
db 073h, 030h, 0fbh, 0ffh
end
