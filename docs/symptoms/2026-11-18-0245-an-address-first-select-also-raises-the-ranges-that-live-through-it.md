# An address-first pointer select also raises the ranges that live through it

Family: locals

**Symptom:** a draft where an inlined getter's pointer select is written address first (`CVector *p =
&m->GetTranslate(); if (!m) p = &tr;`) to raise the pointer's colour priority, and putting the plain getter back
changes a register far from the select, in a range the select never touches. The plain getter's IL has a non-null arm
block of its own (the `return m->GetTranslate();` arm), and every range live through that block without a reference
pays `w * n` there. The address-first form puts that def in the test block, so the block goes and those ranges gain.
On CTaskUtilityLineUpPedWithCar::ProcessPed (6513a0) pAnim, live from `if (pAnim)` to the GETOUT case, is 32 with
both of hd16's address-first forms, 31 with either one and 30 with Android's two plain getters. At 30 it ties with
tv1778 (30, higher order), which is coloured first and takes ebp, the swap earlier agents fought with an invented
second switch arm.

**Try:** when you weigh such a form, read the first colouring's `node` lines of the ranges live across the select as
well as the pointer's own. To go back to the plain getter you need what the form gave those ranges too. On 6513a0 that's
three priorities with no code (water pointer 9 -> 13, gravity pointer 12 -> 13, pAnim 30 -> 31). A probe gives each one
its own point and takes one off pAnim (all three probes: 36/36). So one codeless lever won't stand in for both forms.
