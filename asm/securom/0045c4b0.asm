; SecuROM's bytes in the slot of ??4CPlayerPedData@@QAEAAV0@ABV0@@Z (45c4b0), by offset from its start (tools/securom_bytes.py)
; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded
; tail 219-298: SecuROM's bytes after its code, to where cl's code ends
org 0219h
db 063h, 0e9h, 0ach, 08ch, 0fah, 0ffh, 012h, 0e9h, 04bh, 064h, 0fah, 0ffh, 0e9h, 048h, 08eh, 0fah
db 0ffh, 0e9h, 083h, 07eh, 0fah, 0ffh, 0e9h, 009h, 09ah, 0fah, 0ffh, 075h, 0e9h, 0a5h, 077h, 0fah
db 0ffh, 0e9h, 05dh, 09eh, 0fah, 0ffh, 0e9h, 0dfh, 06ah, 0fah, 0ffh, 012h, 008h, 004h, 00dh, 029h
db 075h, 0b3h, 029h, 0e9h, 0feh, 062h, 0fah, 0ffh, 0e9h, 049h, 05dh, 0fah, 0ffh, 09eh, 0e9h, 074h
db 075h, 0fah, 0ffh, 0e9h, 03bh, 03ch, 0fah, 0ffh, 0e9h, 01dh, 0a1h, 0fah, 0ffh, 061h, 0e9h, 0d7h
db 058h, 0fah, 0ffh, 0e9h, 09ah, 07eh, 0fah, 0ffh, 067h, 0e9h, 019h, 086h, 0fah, 0ffh, 0e9h, 0c6h
db 064h, 0fah, 0ffh, 010h, 0e9h, 058h, 0a5h, 0fah, 0ffh, 0e9h, 0d9h, 0a6h, 0fah, 0ffh, 0e9h, 01bh
db 04ah, 0fah, 0ffh, 041h, 0e9h, 011h, 06dh, 0fah, 0ffh, 0e9h, 087h, 06eh, 0fah, 0ffh, 078h
end
