; SecuROM's bytes in the slot of ?TellGangMembersTo@CGangWars@@SAXH@Z (444530), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 2df-2e0: SecuROM's bytes after its code, to where cl's code ends
org 02dfh
db 0bah
end
