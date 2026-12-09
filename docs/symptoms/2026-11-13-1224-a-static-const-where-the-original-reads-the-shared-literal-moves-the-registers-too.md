# A `static const` float where the original reads the shared literal moves the registers too

Folded into docs/decompiling.md#constants-and-data on 2026-11-14.

Family: data

**Symptom:** a draft that is Android's text keeps a pointer on the stack that the original has in a register, with
every other instruction the same, and a count of constant reads (the original's asm against the draft's object:
helpers/ch17/multi.py) says the original reads a shared literal more often than the draft does.
`CPed::MakeTyresMuddySectorList` (6ae0d0, Automobile.cpp): the original reads the shared 1.0f (`fOne`) eight times and
the draft six, 1016 bytes off, `this` not in edi through the wheel loops.

**Try:** find which comparisons the two missing reads are. There, `pCar->m_aWheelRatios[i] < BILLS_EXTENSION_LIMIT`
and the bike's: Automobile.h has `static const float BILLS_EXTENSION_LIMIT = 1.0f;`, cl reads the file's own copy of
it, and the original's `fcomp` reads the pooled literal, so those two tests are written `< 1.0f` in this function
(`CPhysical::ProcessCollision`'s resets already are, for another reason). The static is one more symbol in the
function and the literal one fewer, and here that decided the registers: 1016 bytes to 746 with the literal in both
loops (937 with it in only one), and to 14 once the two `MIN(m_fMass / 1000.0f, 1.0f)` were `MIN(1.0f, ...)`, which
by itself had made the draft worse (1084) and been set aside for it. So when a form the asm asks for (`fld 1.0; fcomp
st(1)`) makes a draft worse, look for a second difference of the same kind before dropping it, and count the constant
reads before reading registers.
