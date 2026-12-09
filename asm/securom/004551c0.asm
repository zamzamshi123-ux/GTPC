; SecuROM's bytes in the slot of ?FindPickUpForThisObject@CPickups@@SAPAVCPickup@@PAVCObject@@@Z (4551c0), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 37-38: SecuROM's bytes after its code, to where cl's code ends
org 037h
db 04ah
end
