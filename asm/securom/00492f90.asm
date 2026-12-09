; SecuROM's bytes in the slot of ?AddScriptEffectSystem@CTheScripts@@SAHPAVFxSystem_c@@@Z (492f90), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 3f-40: SecuROM's bytes after its code, to where cl's code ends
org 03fh
db 0f9h
end
