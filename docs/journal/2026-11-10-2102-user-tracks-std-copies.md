# The user track player's std copies

## Done

- 49 of the std functions between 4f2ee0 and 4f45c0 (#136) match as the copies `UserTracks.cpp` already emits:
  - `char_traits<char>`'s `assign`, `length`, `copy` and `move`;
  - `basic_string<char>`'s `_Myptr`, `size`, `max_size`, `_Inside`, `_Eos`, `_Tidy`, `_Copy`, `assign`, and its
    copy and `const char *` constructors, with `_String_val`'s;
  - `logic_error`'s and `length_error`'s constructors from a string;
  - `vector<tUserTrackInfo *>`'s constructor, destructor, `size`, `max_size`, `begin`, `operator[]`, `_Buy`,
    `_Destroy`, `_Tidy` and `_Xlen`, with `_Vector_val`'s;
  - the allocators' constructors, `allocate`, `deallocate`, `destroy` and `max_size`, for `char` and
    `tUserTrackInfo *`;
  - `_Ptrit`'s constructor, `operator*` and `operator+`, and `_Allocate`, `_Ptr_cat`, `_Destroy` and
    `_Destroy_range`.
- Nothing calls most of them: the link keeps COMDATs nothing references.

## Learned

- I found them by comparing each function's bytes, with the relocations masked, against every std COMDAT in
  `build/src/*.obj`. Then `try-func.py --accept` ran on the candidates in order: `tUserTrackInfo` and `char` ones
  first, and none already recorded. Copies with no relocations match more than one name (an allocator's copy
  constructor and `_Vector_val`'s, say), so the order matters there, not the bytes.

## Left

- 4f34b0, 4f3550 and 4f3570 (a second `operator*` and two more `_Ptr_cat`s), whose candidates are recorded already.
- The ones `UserTracks.cpp` doesn't emit, as `writeSaUtraxDat` is a draft: `push_back` (4f4620), `insert`'s helpers
  (4f4320, 4f45d0), and the rest between 4f3450 and 4f3d80.
