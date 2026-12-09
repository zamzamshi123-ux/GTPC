; SecuROM's bytes in the slot of ?AddToBuildingSwapArray@CTheScripts@@SAXPAVCBuilding@@HH@Z (481140), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail b6-ba: SecuROM's bytes after its code, to where cl's code ends
org 0b6h
db 0ffh, 0b7h, 0ebh, 060h
end
