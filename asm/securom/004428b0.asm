; SecuROM's bytes in the slot of ?DoWeaponStuffAtStartOf2PlayerGame@CGameLogic@@SAX_N@Z (4428b0), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail cd-ce: SecuROM's bytes after its code, to where cl's code ends
org 0cdh
db 02ch
end
