# At equal priority the allocator colours the higher `order` first

Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.

Family: locals

**Symptom:** two ranges in the colour log have the same `prio` and the one with the larger `order` is taken off first,
where docs/decompiling.md said the smaller one goes first (#2348 saw it on 5d9780). It is the larger one, always: C2.DLL's
insertion into the sorted list (`107270f9`, colour_sorted_insert in the IDA copy under ida/reg) compares `prio` as a
signed number, highest first, then `order` as an unsigned number, highest first, and a range equal on both goes in front
of those already there, so of two exact ties the one put in later is coloured first. The list is built (`1072550c`) by
walking the 1024 hash buckets of the ranges' numbers (number mod 1024) upwards, newest range first within a bucket, so
on a first colouring the exact tie goes to the higher-numbered range. Seen on tiny cases: five ranges at `prio=28` come
off in `order` 31, 22, 13, 4, 0; two locals at `prio=12` in `order` 20 then 15 (helpers/idareg/t/t4.cpp, t5.cpp), and on
6513a0, where the inlined ComputeCriticalBlendTime's group pointer (`prio=30 order=410`) goes before pAnim (`prio=30
order=132`).

**Try:** to swap two tied ranges, move a priority by one point rather than looking for an order: an order is where the
range's last reference is, and moves with it. The priority formula is in the 1113 file of this date.
