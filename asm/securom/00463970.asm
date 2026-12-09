; SecuROM's bytes in the slot of ?ResetArrayElement@CStuckCarCheck@@AAEXG@Z (463970), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 68-6a: SecuROM's bytes after its code, to where cl's code ends
org 068h
db 0ebh, 09ch
end
