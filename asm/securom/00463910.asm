; SecuROM's bytes in the slot of ?RemoveCarFromCheck@CUpsideDownCarCheck@@QAEXH@Z (463910), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 26-2a: SecuROM's bytes after its code, to where cl's code ends
org 026h
db 0ebh, 0d5h, 01fh, 019h
end
