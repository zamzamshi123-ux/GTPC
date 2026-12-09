; SecuROM's bytes in the slot of ??0CDecisionMakerTypes@@AAE@XZ (4650f0), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 19f-1a7: SecuROM's bytes after its code, to where cl's code ends
org 019fh
db 0ffh, 0e9h, 0dch, 0eeh, 0f9h, 0ffh, 0f2h, 0b4h
end
