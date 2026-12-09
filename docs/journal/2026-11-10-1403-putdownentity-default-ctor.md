# CTaskSimplePutDownEntity's default constructor: 13 bytes to 6

The draft (691990) stored `0.6f` as an immediate; the original loads it from 870a68, a constant in TaskSecondary.cpp's
read-only data (the literal's `__real@3f19999a` is at 858cc8, so it can't be a literal). Declared
`extern "C" const float unk_870a68;`, as Transmission.cpp and watercannon.cpp do theirs, with its alias for the
non-matching link. What's left: the original stores the member before the vtable pointer, where cl stores the vtable
first, as it does in the three other constructors (which load their argument first). Defining the constant after the
constructor and setting the member in the body didn't move it, so it stays a draft.
