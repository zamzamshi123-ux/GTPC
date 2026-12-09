; SecuROM's bytes in the slot of ?RemoveAllRecordingsThatArentUsed@CVehicleRecording@@SAXXZ (45a160), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 43-47: SecuROM's bytes after its code, to where cl's code ends
org 043h
db 0ebh, 01eh, 0ebh, 000h
end
