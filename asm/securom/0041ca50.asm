; SecuROM's bytes in the slot of ?FindPoliceBoatMissionForWantedLevel@CCarAI@@SACXZ (41ca50), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; sequence 17-19=17-1c: SecuROM's in place of cl's +17-+19
org 017h
db 068h, 000h, 000h, 000h, 000h
end
