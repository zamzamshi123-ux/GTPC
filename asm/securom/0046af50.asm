; SecuROM's bytes in the slot of ?ScriptTaskPickUpObject@CRunningScript@@QAEXH@Z (46af50), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; sequence 126-128=126-12b: SecuROM's in place of cl's +126-+128
org 0126h
db 068h, 000h, 000h, 000h, 000h
; sequence 1c3-1c5=1c6-1cb: SecuROM's in place of cl's +1c3-+1c5
org 01c6h
db 068h, 004h, 000h, 000h, 000h
end
