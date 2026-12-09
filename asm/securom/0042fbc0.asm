; SecuROM's bytes in the slot of ?ScriptGenerateOneEmergencyServicesCar@CCarCtrl@@SA_NIVCVector@@@Z (42fbc0), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; sequence 3d-3f=3d-42: SecuROM's in place of cl's +3d-+3f
org 03dh
db 068h, 000h, 000h, 000h, 000h
end
