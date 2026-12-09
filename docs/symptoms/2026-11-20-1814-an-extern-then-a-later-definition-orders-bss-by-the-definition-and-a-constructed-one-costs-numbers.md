# An extern then a later definition orders `.bss` by the definition, and a constructed one costs numbers

Family: data

**Symptom:** a file's `.bss` needs a global's definition in one place for the order (Android defines it at the top),
but its first use, or a count-fragile function's window, needs its symbol earlier or the file's numbers unchanged.
Camera.cpp's `gHandShaker`, `gTargetCoordsForLookingBehind`, `TheCamera`, `gIdleCam`, `StoreMatrixForMirror` and
`gpCamColVars` (b6eca0-b6fe88), and its zero-initialised `gbFirstPersonRunThisFrame` to `gbExitCam` (b6ec20-b6ec79).

**Try:** keep the `extern` (or the header's declaration) where it was and put the definition where the order needs it.
Under `/Yu`, both the zero-initialised run and the constructed run come out in the order of the definitions, not of
the first declaration: `extern float gPedClipDist;` at Camera.cpp's 4263 with `float gPedClipDist = 0.0f;` at the end
of the file comes out after `bAvoidTest1` (9219), as the original has it. A definition after a declaration adds no
number (bss-order.py and il-dump.py, dat9). One with a constructor does: `CMatrix StoreMatrixForMirror;` moved from
4593 to the end took 6 numbers off everything between, and renumbered the function statics' guards after it by 3
(`?$S26@?EA@??CameraColDetAndReact` to `$S23`). `CHandShaker gHandShaker[6];` in place of its extern cost 9, and
`TheCamera` with `gIdleCam` 10. So moving a constructed global moves the count-fragile functions between the two
places, and the `$S` names in config/data and config/aliases need renaming (il-dump.py `--grep '^\?\$S'`).

An extern kept only for its symbol number, with no use above the definition and none in Android's text, is a count
lever, not a backed declaration. pay12 (#3786) removed Camera.cpp's `extern CHeliCamSettings gHCM[1];` as a fix
([11-22-0402](2026-11-22-0402-an-extern-that-only-gives-a-global-its-symbol-number-early-is-an-unbacked-count-key-so-check-cwbases-decl-site-and-removing-it-is-a-fix.md)).
