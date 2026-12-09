; SecuROM's bytes in the slot of ?TellOccupantsToLeaveCar@CCarAI@@SAXPAVCVehicle@@@Z (41c760), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; sequence 44-46=48-4d: SecuROM's in place of cl's +44-+46
org 048h
db 068h, 034h, 000h, 000h, 000h
end
