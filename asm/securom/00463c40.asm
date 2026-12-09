; SecuROM's bytes in the slot of ?ClearStuckFlagForCar@CStuckCarCheck@@QAEXH@Z (463c40), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 1d-21: SecuROM's bytes after its code, to where cl's code ends
org 01dh
db 0f9h, 0f9h, 0ffh, 0ech
end
