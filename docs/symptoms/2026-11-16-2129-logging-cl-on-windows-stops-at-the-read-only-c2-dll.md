# logging-cl.py on Windows stops at the read-only C2.DLL

Family: tools

**Symptom:** On Windows (Git Bash, a fresh worktree with `deps` as a junction), the first `python tools/logging-cl.py ...`
stops in `make_copy` with `PermissionError: [WinError 5] Access is denied: '...build\logging-cl\BIN.partial\C2.DLL'`:
`shutil.copytree` keeps the toolchain's read-only attribute, and `os.remove` can't delete a read-only file there. Run
again, it fails the same way. Once the copy exists, `/nologo`, `/c`, `/D...` and `/Fo...` given from Git Bash are
turned into `C:/Program Files/Git/...` paths by MSYS (`LNK1181: cannot open input file 'C:/Program Files/Git/nologo.obj'`),
and `/Isrc` relative to the worktree didn't find `rwplcore.h`.

**Try:** Make the copy by hand once (seen working for `CPickup::Update`, 457410): copy `deps/vc7/BIN` to
`build/logging-cl/BIN.partial` with `shutil.copytree(..., copy_function=shutil.copyfile)` (no attributes), delete its
`C2.DLL`, run `tools/patch-c2.py deps/vc7/BIN/C2.DLL build/logging-cl/BIN.partial/C2.DLL`, and rename the folder to
`BIN`. Then run the compiler with `MSYS_NO_PATHCONV=1`, the build's flags (`/O2 /Gy /GX /MT /J`, plus `/DNONMATCHING`
for a draft) and absolute Windows include paths (`/IX:\...\src`, `/IX:\GTASADECOMP\deps\rw36\RW36\Graphics\rwsdk\include\d3d9`).
