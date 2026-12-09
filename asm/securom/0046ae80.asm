; SecuROM's bytes in the slot of ?Add@CPatrolRoute@@QAE_NABVCVector@@ABVCAnimNameDescriptor@@@Z (46ae80), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 68-6c: SecuROM's bytes after its code, to where cl's code ends
org 068h
db 0ffh, 0ebh, 093h, 089h
end
