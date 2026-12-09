# CDirectory's deleting destructor, streaming.cpp's copy (#11)

**Done:** CDirectory's deleting destructor (407670, labelled `ZN10CDirectoryD0Ev`), which streaming.cpp already emits as
`??_GCDirectory@@QAEPAXI@Z`, compares byte for byte and is accepted from there with no new source. Scans that paired
the `D0` label with `??1` missed it: a deleting destructor is `??_G`.

**Left:** `nullsub_217` (407690), a bare `ret` nothing places; the rest of #11 as before.
