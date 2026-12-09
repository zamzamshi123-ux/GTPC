; SecuROM's bytes in the slot of ?PlayAnimScriptCommand@CRunningScript@@QAEXH@Z (470150), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; sequence 70-72=70-75: SecuROM's in place of cl's +70-+72
org 070h
db 068h, 008h, 000h, 000h, 000h
; sequence 143-143=146-148: SecuROM's in place of cl's +143-+143
org 0146h
db 08bh, 0c9h
; sequence 18d-18f=192-197: SecuROM's in place of cl's +18d-+18f
org 0192h
db 068h, 000h, 000h, 000h, 000h
end
