# A new SDK under deps/ has to reach the main checkout and every worktree, or their builds fail at its first include once the PR merges

Family: tools

**Symptom:** right after a merge, a checkout of `main` stops building at a unit nobody touched, on an include or
library outside `src/`. On 2026-11-28 that was #4299 (sdki, merged 02:20Z: the Ogg Vorbis SDK 1.0.1) and #4296 (adt,
02:25Z: the EAX 4.0 SDK's `eax.h`):

- AEAudioChannel.cpp:13 and AEAudioHardwarePC.cpp:20 include `../../../deps/eax40/include/eax.h`.
- build.py puts `deps/oggvorbis-win32sdk-1.0.1/include` on every unit's include path (tools/build.py:153-154) and
  links its `lib/vorbisfile.lib` (:105).

Those files aren't in the repo. They're SDK files `tools/fetch-deps.sh` downloads and checks against their sha256,
`extract-deps.sh` unpacks and `package-deps.py` packs into the CI zip
([third-party.md](../third-party.md#proprietary-kept-in-deps)). So the PR builds for its author and for CI. Every other
checkout has no such folder until someone fetches it. evh2 found it when it merged origin/main 4ac7189ac into #4303's
branch: its worktree's build failed at AEAudioChannel.cpp.

On zsrv's machine a worktree's `deps/` is a folder of symlinks to the main checkout's (zsrv's `new-worktree` script,
which isn't in the repo). Its loop skips a name the main checkout lacks without a word:

```bash
for d in vc7 vc6 ... wmfsdk9 eax40 oggvorbis-win32sdk-1.0.1; do [ -e "$MAIN/deps/$d" ] || continue; ln -s "$MAIN/deps/$d" "$wt/deps/$d"; done
```

So the gap had three places:

- **The main checkout** had neither folder. evh2 fetched both into `.wt/evh2/deps` only (sha256 OK), and they were
  copied into the main checkout's `deps/` at 02:55Z.
- **The script's list** didn't name them. The two names were added at 03:09Z, so worktrees made since have the links
  (doc68's has both).
- **Worktrees made before that** keep their old links. At 05:10Z `.wt/aud38` still had neither.

**Try:** when a PR adds a folder under `deps/` (its `fetch-deps.sh` line is the sign), do three things once it merges:

1. In the main checkout, run `run-tool fetch-deps.sh` and then `run-tool extract-deps.sh`. Both are run-tool's
   allowed names, and the fetch checks the sha256.
2. Add the folder to `new-worktree`'s list.
3. Link it into every live worktree: `ln -s "$MAIN/deps/<name>" .wt/<w>/deps/`. Then check:
   `for w in .wt/*/; do [ -e "$w/deps/<name>" ] || echo "$w"; done`.

A build that breaks on a missing header or `.lib` from `deps/` right after a merge is the machine's, not the code's.
Look at `deps/` first. build.py still ends `matches` on main 05fc11ddc with both SDKs linked (doc68, 23343eaae1b8ec10).

**It came again while this was written.** #4307 (the maintainer's, merged 05:18Z as 53e5f2cc6) adds a third folder,
`deps/eax-unified`. Both links now take its `lib/eax.lib` (tools/build.py's `EAX_LIBRARY`), and fetch-deps.sh has a
line for it. At 05:23Z the main checkout had no `deps/eax-unified` and `new-worktree`'s list didn't name it, so the
three steps above apply to it too.

**Done for `eax-unified`** (zsrv's coordinator, after doc68's #4309, 2026-11-28 ~05:25Z): the three steps, as above.

1. `deps/eax-unified/lib/eax.lib` was fetched into the main checkout. Its sha256 is
   0c18782e18790cef..., the value fetch-deps.sh's line checks.
2. The name was added to `new-worktree`'s list, which now ends `... wmfsdk9 eax40 eax-unified
   oggvorbis-win32sdk-1.0.1`.
3. It was linked into the live worktrees.

So a worktree needs every `deps/` folder any merged PR added, not only the newest. `new-worktree` still skips a name
the main checkout lacks without a word, so the list and the main checkout have to agree. At 09:30Z every worktree
under `.wt/` that has a `deps/` folder (3) links `eax40`, `eax-unified` and `oggvorbis-win32sdk-1.0.1`. doc69's
worktree, made from origin/main after #4316, has all three, and build.py ends `matches` (23343eaae1b8ec10) before and
after a `--link-only --link7` run.
