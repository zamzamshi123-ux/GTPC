; SecuROM's bytes in the slot of ?DealWithNewPedPacket@CReplay@@SAPAVCPed@@PAVCPacketNewPed@@_NPAVCPacketPlayerClothes@@@Z (45cea0), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; sequence 5d-5f=5d-62: SecuROM's in place of cl's +5d-+5f
org 05dh
db 068h, 000h, 000h, 000h, 000h
end
