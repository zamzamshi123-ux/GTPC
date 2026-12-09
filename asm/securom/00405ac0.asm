; SecuROM's bytes in the slot of ?AddIplSlot@CIplStore@@SAHPBD@Z (405ac0), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 90-91: SecuROM's bytes after its code, to where cl's code ends
org 090h
db 0ffh
end
