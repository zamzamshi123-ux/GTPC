; SecuROM's bytes in the slot of ?ReadStreamedScriptData@CStreamedScripts@@QAEXXZ (470750), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail b9-be: SecuROM's bytes after its code, to where cl's code ends
org 0b9h
db 057h, 0ebh, 0abh, 0a6h, 0a3h
end
