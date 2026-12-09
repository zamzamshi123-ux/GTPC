; SecuROM's bytes in the slot of ?RestorePedsWeapons@CGameLogic@@SAXPAVCPed@@@Z (441d30), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 78-7c: SecuROM's bytes after its code, to where cl's code ends
org 078h
db 00dh, 0fch, 0ffh, 000h
end
