# 2026-11-06: FurnishOffice from source

**Done:** the seven `Office_` functions and `FurnishOffice` that #195 lists by name match. Its other three, `sub_599bb0`,
`sub_599dc0` and `sub_599ef0`, are `Shop_` functions, and go with #196.

**Learned:** the callers pass `-1` where Android's source has `0`, which it says is unknown as the argument is unused.
`dir2` is a real `if`/`else`, not a default that's overwritten: the `mov eax, 2` sits between the two tests.
