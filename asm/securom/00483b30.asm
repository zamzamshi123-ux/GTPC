; SecuROM's bytes in the slot of ?AddScriptSphere@CTheScripts@@SAHIVCVector@@M@Z (483b30), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 6f-70: SecuROM's bytes after its code, to where cl's code ends
org 06fh
db 036h
end
