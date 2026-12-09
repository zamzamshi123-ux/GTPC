; SecuROM's bytes in the slot of ?RemoveAllUnusedModels@CStreaming@@SAXXZ (40cf80), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 4b-4f: SecuROM's bytes after its code, to where cl's code ends
org 04bh
db 0ffh, 0ffh, 0ebh, 0b7h
end
