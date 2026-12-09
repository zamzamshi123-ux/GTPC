; SecuROM's bytes in the slot of ?ResetAreaCodeForVisibleObjects@CEntryExitManager@@SAXXZ (43ed80), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 30-34: SecuROM's bytes after its code, to where cl's code ends
org 030h
db 01ah, 0fch, 0ffh, 037h
end
