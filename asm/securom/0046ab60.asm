; SecuROM's bytes in the slot of ?AddToWaitingForScriptBrainArray@CTheScripts@@SAXPAVCEntity@@F@Z (46ab60), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 50-54: SecuROM's bytes after its code, to where cl's code ends
org 050h
db 094h, 06ah, 040h, 0c7h
end
