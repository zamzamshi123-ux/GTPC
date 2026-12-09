# 2026-11-06: CBaseModelInfo from source

**Done.** 15 of 23 functions of `Game/ModelInfo/BaseModelInfo.cpp` (#90) match, straight from Android's text. `CBaseModelInfo`
now has its real members: this binary has no model name, so the hash key is followed by the refs at 0x8 and the rest sit 0x15
lower than Android's.

**Learned.** `Get2dEffect` calls `Get2dEffectStore()` before it reads `m_n2dEffects`, with `i` kept in a register across the
call. `store[m_n2dEffects + i]` through `operator[]` works out the index first, so it has to be `.FirstElement()[...]`.

**Decided.** The last eight stay in asm. `4c4da0`, `4c4db0`, `4c4dc0`, `4c4df0`, `4c4e00`, `4c4e10`, `4c4e20` and `4c4e30` have
no references at all: two jumps to `GetFirstAtomic` and `GetAnimHierarchyFromClump`, one to `strcasecmp`, a test for a
skinned clump, three flag getters (0x100, 0x200, 0x800) and an empty function. Nothing says which classes they belong to.

**Next.** `CAtomicModelInfo`, whose unit holds `~CBaseModelInfo` and the other inline virtuals.
