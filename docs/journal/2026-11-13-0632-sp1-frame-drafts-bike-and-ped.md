# 2026-11-13: two frame drafts read with the frame log (sp1)

**Done:** with the log of cl 13's frame packing (#2154), read the drafts whose stack slots are what's left.

- `CBike::ProcessControl` (6b9250, #274): the frame is the original's now, 1575 -> 1377 bytes. One line of source: the
  bar steer limit's product is assigned to `fAdhesiveLimit`, not `fSteerLimitNotSkid` (FAKEMATCH #2155, as Android has
  the other). What's left is scheduling and operand order, not slots.
- `CPed::ProcessEntityCollision` (5e2530, #23): no code change, 41 bytes. Its comment now says which locals the
  original has in each of the three slots that differ, the form that gives that sharing (the landing speed's 2D
  magnitude kept in `fHitGround`), and why that form is 76 bytes: one slot's sort key is a reference short.
- `CPed::KillPedWithCar` (5f0360) isn't a frame draft: 2450 bytes, and the original's frame is 4 bytes bigger with a
  temporary this doesn't have. `CBulletTraces::AddTrace` (723750) has had its slots right since #2142. 4c9680 and 5f5a30
  were claimed (zsrv's triage) and 42f5a0 and 4a1940 match already, so none of those were touched.

How: the original's offset for each local comes from lining the draft's listing (which names every stack operand) up
with the diff's two columns, as the instructions are the same. A model of the packing, checked against the log for both
functions, then says which single changes to the packing list give the original's slots. For the bike, moving
`fSteerLimitNotSkid` up to anywhere ahead of `pColData` did (so 5 references or more, as a fourth would come after
`pColData`'s fourth), and no pair made live together did. For the ped, no
single move did; two did (`fHitGround` ahead of the loop's temporary, the magnitude ahead of `fHurtSpdVert`), and one
variable holding both values is both moves at once.

**Learned**
- A local in the wrong slot can be a local the original doesn't have: the value is kept in another one that's in scope.
  The sign is a variable that would need more references than its own statements can give it
  (docs/symptoms/2026-11-13-0632-*).
- Android's source has the same declarations in both places (`float fAdhesiveScalar, fAdhesiveLimit;` ahead of the steer
  block that doesn't use the second; `fHitGround` declared with the hurt speeds, long before its first use there), so a
  declaration that looks early is worth a look.
- Getting the sharing right can make the byte count worse, as it changes the slots' keys and so their order.

**Next**
- 5e2530: a 23rd reference in the 8-byte slot (the loop's temporary, `fVertThreshHold`, `bGetAllCollisions`,
  `fHurtSpdHorz`, the lighting's `night`, `GetLocalDirection`'s argument) with the magnitude in `fHitGround`.
- 6b9250: the operand orders from 6bc27f on, which ch8's note puts down to the count of C2's temporaries.
