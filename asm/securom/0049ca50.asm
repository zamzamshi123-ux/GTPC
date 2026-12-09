; SecuROM's bytes in the slot of ?Init@CStuntJumpManager@@SAXXZ (49ca50), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 5f-60: SecuROM's bytes after its code, to where cl's code ends
org 05fh
db 051h
end
