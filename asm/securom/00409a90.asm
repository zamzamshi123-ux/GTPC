; SecuROM's bytes in the slot of ?sub_409a90@CStreaming@@SA_NH@Z (409a90), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 16d-175: SecuROM's bytes after its code, to where cl's code ends
org 016dh
db 01dh, 000h, 03dh, 0e9h, 0ceh, 0c0h, 0ffh, 0ffh
end
