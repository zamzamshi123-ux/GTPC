; SecuROM's bytes in the slot of ?ReadObjectNamesFromScript@CTheScripts@@SAXXZ (486720), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 50-51: SecuROM's bytes after its code, to where cl's code ends
org 050h
db 0eeh
end
