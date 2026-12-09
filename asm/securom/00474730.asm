; SecuROM's bytes in the slot of ?InitialiseSpecialAnimGroupsAttachedToCharModels@CTheScripts@@SAXXZ (474730), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 1c-1d: SecuROM's bytes after its code, to where cl's code ends
org 01ch
db 07ch
end
