; SecuROM's bytes in the slot of ?TestForPedTrafficLight@CPathFind@@QAE_NVCNodeAddress@@0@Z (44d480), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 97-9b: SecuROM's bytes after its code, to where cl's code ends
org 097h
db 0fbh, 0ffh, 0ebh, 079h
end
