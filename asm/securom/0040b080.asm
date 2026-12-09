; SecuROM's bytes in the slot of ?RemoveCurrentZonesModels@CStreaming@@SAXXZ (40b080), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 2ac-2b1: SecuROM's bytes after its code, to where cl's code ends
org 02ach
db 0ffh, 0ebh, 099h, 0ebh, 081h
end
