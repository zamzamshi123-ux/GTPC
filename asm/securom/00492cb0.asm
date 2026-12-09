; SecuROM's bytes in the slot of ?AddUserByType@CEffectUserList@@QAE_NH@Z (492cb0), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 30-31: SecuROM's bytes after its code, to where cl's code ends
org 030h
db 016h
end
