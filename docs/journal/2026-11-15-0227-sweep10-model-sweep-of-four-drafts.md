# 2026-11-15: sweep10, the cl 13 models applied to four close game drafts

**Done.** Ranked the game drafts with `tools/rank-drafts.py` and took four close ones that nobody held in the last six
hours, did not belong to our other agents, and had not just been through solo94's pass with the scheduler and allocator.
For each I read the logging compiler's colour or x87 lines and compared them with the model that decides the difference.
None of them matches yet. Each draft's comment now records what the log shows.

- `CTrailer::SetupSuspensionLines` (6cf1a0): register model (#2451). tv684 is dropped and coloured again as a split piece,
  and its memory home is stored at its def, in the test's block. The original's store comes after the parent's read, so
  its home is a second range that starts in the if's block. Every copy that could start one gets folded into tv684 by
  copy propagation, so the draft stays at 25 bytes.
- `GetMovieMedia` (4e7990): C2 colours `err` web by web: two early-return webs in eax, and one esi web for
  NewMovieFromFile and invalidMedia. The original's `mov eax, 0FFFFF827h` is an eax web whose use is the return op. A
  merged OSErr result gives that web, but it turns the last path's copy into `mov eax, esi`, where the original has the
  return op's `mov ax, si`.
- `cTransmission::CalculateDriveAcceleration` (6d05e0): x87 model (#2481). fMult's weight (4) is below fScale's (6), so
  fMult is refused, and its declaration's def is stored ahead of the gear test. Defs in each branch raise fMult to 7, and
  then fScale is spilled instead. The original fits a refused def in a block that only the first two branches reach,
  which the copy after allocation then duplicates into both. The `||` form that builds such a block lays the branches out
  in the wrong order.
- `CAEBankLoader::readAudioStreams` (4dfe30): the original stores NumBytes straight after Size. Written that way,
  pSound's priority rises from 104 to 160, but Size (336) is coloured first and takes eax on a tie, and NextOffset follows
  it. The original needs Size to prefer ecx.

**Learned.** A returned short constant compiles to `mov ax, imm16` (its constant costs 0, so it gets no colouring
range). A 32-bit `mov reg, imm32` for a short means the value was a variable's web. Raising one float's x87 weight above
another's makes the allocator spill the other one, and a single flipped verdict like that rewrites both branches.

**Next.** Find out what puts 6d05e0's refused def in a block shared by only two branches, and what gives 4dfe30's Size an
ecx preference. A copy into an ecx-bound range is the lead.
