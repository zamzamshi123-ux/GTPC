; SecuROM's bytes in the slot of ?RemoveInteriorLinks@CPathFind@@QAEXH@Z (44df60), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 40-44: SecuROM's bytes after its code, to where cl's code ends
org 040h
db 0ffh, 022h, 0ebh, 06bh
end
