; SecuROM's bytes in the slot of ?RemoveFromResourceManager@CScriptResourceManager@@QAEEHIPAVCRunningScript@@@Z (470510), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; sequence ce-d1=ce-d9: SecuROM's in place of cl's +ce-+d1
org 0ceh
db 050h, 0b8h, 0ffh, 0ffh, 0ffh, 0ffh, 03bh, 0f0h, 08dh, 009h, 058h
end
