# Two equal spill temporaries swap slots when a product of two equal factors commutes on their numbers mod 4

Family: locals

**Symptom:** two 4-byte spill temporaries with the same reference count (3, key 750) take each other's slots, and
nothing else differs; the function matches only at some counts of unused locals ahead of it, with period 4.
`CCarCtrl::GetAIHeliToAttackPlayer` (42f3c0, FAKEMATCH #1328's three unused ints): at 0 pads `mov [esp+18h], edx`
where the original has `[esp+14h]`; 3, 7, 11 and 15 pads match (crA, #3526).

**Try:** follow the chain back from the frame with the logging compiler (crG, carctrl.cpp compiled with the build's
flags at 0, 1 and 3 pads):

1. The frame's list is the same at 0 and 3 pads except for the order of the two GetPosition() pointer temporaries'
   last references (`frame refs ... tv355 $T82876 $T82891` against `... tv355 $T82888 $T82873`), which are their
   reloads: a tie in the list goes to the one whose last reference comes first
   ([the stack frame](../decompiling.md#the-stack-frame)).
2. The reloads follow the colouring: `tv82` and `tv89` (the two pointers) both have `prio=44`, and the tie goes to the
   higher `order` (the place of the last reference), 139 against 133, which they swap between 0 and 3 pads. They get
   `edi` and `ebx` in the other order, and everything after follows.
3. The places come from one commute decision, line 2947's y term
   `(FindPlayerCoors().y - pVeh->GetPosition().y) * (FindPlayerCoors().y - pVeh->GetPosition().y)`: two factors equal
   in shape, each reading its own FindPlayerCoors `$T`. Their ranks are equal but for the low 16 bits, where the
   `$T`'s C2 number n counts `n * 0x4000` (`$15` 809.0986, `$16` 809.4988, `$17` 809.898a, `$18` 809.c98c, `$19`
   809.098e), so only `n mod 4` survives, and the higher rank goes first. The second factor (n + 1) goes first except
   when n is 2 mod 4. Our text without pads has n = 15; the original's order needs 18 (or 14).

So the pad is a residue of the C2 numbering, and one numbered symbol fewer ahead of line 2947 would do as well as
three more (crA's #3526 table lists what counts). libGTASA's DWARF declares exactly pHeli, FlightDirection and
Distance, which our text has, and lines 11367-11369 hold no code, so no backed construct was found; the tag stays. A
`commute` line that moves is the place to look for any frame tie of this kind: diff the function's `commute` lines
between a matching and a failing count before reading the frame.
