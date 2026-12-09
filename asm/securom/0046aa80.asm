; SecuROM's bytes in the slot of ?RequestAttractorScriptBrainWithThisName@CScriptsForBrains@@QAEXPBD@Z (46aa80), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; sequence 33-35=33-38: SecuROM's in place of cl's +33-+35
org 033h
db 068h, 010h, 000h, 000h, 000h
end
