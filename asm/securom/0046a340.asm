; SecuROM's bytes in the slot of ??0CAnimNameDescriptor@@QAE@PBD0@Z (46a340), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 31-32: SecuROM's bytes after its code, to where cl's code ends
org 031h
db 032h
end
