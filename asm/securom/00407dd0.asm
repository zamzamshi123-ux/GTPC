; SecuROM's bytes in the slot of ?IsCarModelNeededInCurrentZone@CStreaming@@SA_NH@Z (407dd0), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 128-12d: SecuROM's bytes after its code, to where cl's code ends
org 0128h
db 0d2h, 0f3h, 0a1h, 0ech, 08fh
end
