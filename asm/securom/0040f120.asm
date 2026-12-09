; SecuROM's bytes in the slot of ?Copy@CCollisionData@@QAEAAV1@ABV1@@Z (40f120), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 458-464: SecuROM's bytes after its code, to where cl's code ends
org 0458h
db 0e9h, 0d9h, 015h, 0ffh, 0ffh, 0e9h, 0a7h, 085h, 0ffh, 0ffh, 0ebh, 096h
end
