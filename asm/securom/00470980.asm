; SecuROM's bytes in the slot of ?AddToListOfConnectedLodObjects@CTheScripts@@SAXPAVCObject@@0@Z (470980), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 9c-a0: SecuROM's bytes after its code, to where cl's code ends
org 09ch
db 0ffh, 0ebh, 0c8h, 045h
end
