; SecuROM's bytes in the slot of ?AddDynamicLinkBetween2Nodes_For1Node@CPathFind@@QAEXVCNodeAddress@@0@Z (44e000), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 191-196: SecuROM's bytes after its code, to where cl's code ends
org 0191h
db 04ch, 09bh, 0fbh, 0ffh, 0bch
end
