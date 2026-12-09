; SecuROM's bytes in the slot of ??0CBoundingBox@@QAE@XZ (40faf0), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 60-64: SecuROM's bytes after its code, to where cl's code ends
org 060h
db 0ffh, 0ffh, 0dfh, 0dbh
end
