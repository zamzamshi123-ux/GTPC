; SecuROM's bytes in the slot of ?Init@CRoadBlocks@@SAXXZ (461100), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 6a-6e: SecuROM's bytes after its code, to where cl's code ends
org 06ah
db 0ebh, 0c0h, 0ebh, 089h
end
