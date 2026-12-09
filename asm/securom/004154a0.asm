; SecuROM's bytes in the slot of ?CheckPeds@CCollision@@SA_NPAVCVector@@0PAM@Z (4154a0), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 8e-92: SecuROM's bytes after its code, to where cl's code ends
org 08eh
db 0ffh, 0ebh, 011h, 005h
end
