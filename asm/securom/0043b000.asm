; SecuROM's bytes in the slot of ?IsConversationAtNode@CConversations@@SA_NPADPAVCPed@@@Z (43b000), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail a2-a3: SecuROM's bytes after its code, to where cl's code ends
org 0a2h
db 0ebh
end
