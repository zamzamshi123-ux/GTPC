# 2026-11-30: (ghci) the pipelines move to GitHub-hosted runners

**Asked (the user, 2026-11-30):** "do away with the self-hosted ci runners", before the repository goes public. The
toolchain zip is public now (https://gtasa.alma.mu/gtasa-buildtools.zip, `config/deps-zip.sha256`), so nothing needs a
secret any more.

## What changed

- `report.yml` and `verify.yml` run on `ubuntu-24.04` (GitHub-hosted, 4 cores and 16 GB for a public repository).
- Both start with a composite action, `.github/actions/toolchain`:
  - Nix, from `cachix/install-nix-action@v31`;
  - `nix/ci-shell.nix`'s packages;
  - the public zip, by `curl`. It's checked against `config/deps-zip.sha256` on every run, cached or not, and unzipped
    at the root;
  - the object cache restored.
- **Nix rather than apt.** `nix/ci-shell.nix` is pinned to `devenv.lock`'s nixpkgs, so the pipelines run the same wine
  (11.0, WoW64) and binutils (2.46) as `devenv shell`. Every store path it needs is on cache.nixos.org (checked
  2026-11-30), so nothing is built but the Python environment's symlinks: about 30 s, 105 MiB for wine. Ubuntu 24.04's
  apt packages would mean wine 9.0 (plus `dpkg --add-architecture i386`) and its own binutils. README says only the Nix
  shell is tried, and wine's version has mattered before (the inherited-pipe hang). The full devenv shell isn't used:
  it also brings ghidra, LLVM, Xorg and ImageMagick, which no pipeline step runs.
- **Caching** (`actions/cache`):
  - The zip is kept by its sha256.
  - `$GTASA_OBJ_CACHE` (`/tmp/gtasa-obj-cache`) is kept under
    `gtasa-objects-v1-<os>-<deps sha256 prefix>-<hash of src, asm, thirdparty, config, tools>`, restored by its prefix.
  - Only `report` on `main` saves either one. `verify` restores `main`'s and never saves, so a pull request (a fork's
    included) can't put anything in a cache another run reads, and pull requests' entries can't evict `main`'s.
- **Timeouts:**
  - job: 180 minutes for verify, 150 for report;
  - steps: build 75, try-func 20, the non-matching link 30, check-relocation 20, link7's check 30, count windows 45,
    and report's LINK 7 links 30 and 45.
- `verify.yml` is `pull_request` instead of `pull_request_target`. A fork's pull request gets no secrets and needs
  none, so the pull request's own tree is checked out (its merge with main) and its own tools run. It stays switched
  off (`disabled_manually`) until the maintainer runs `gh workflow enable verify.yml`.
- **verify.yml is the merge gate** (the maintainer, 2026-11-30: merges are to be decided by the pipeline's checks once the
  repository is public). It's one job, `gates`, which fails if any gate does:
  - `build.py` ends in `matches`;
  - `build/gta_sa.exe` and `build/gta_sa_original.exe` are `config/gta_sa.sha256` (23343eaae1b8ec10...), and
    `build/gta_sa_normal.exe` is `config/gta_sa_normal.sha256`;
  - `try-func.py --all` (exits 1 unless `0 failed`);
  - `build.py --nonmatching --link-only`;
  - `check-relocation.py` (exits 1 on any unexplained byte);
  - `link7.py --nonmatching --check`;
  - `gen-ide.py --check` and `check-build-tools.py`;
  - `count-windows.py --shifts -2:2 --check config/count-windows.csv`.

  A pull request that only touches `docs/` skips the build, and `gates` still succeeds. The changed files are worked
  out inside the job, not with a `paths` filter, because a filtered-out workflow reports nothing and the required check
  would never arrive. Every step runs under `shell: bash`, so a gate piped into `tee` or `tail` still fails the step.
- **count-windows.py has a pass/fail now.** `--check FILE` exits 1 if a function doesn't match at 0, or if its window
  is narrower than `config/count-windows.csv` (address, down, up: main's room within -2..+2, measured on b9529eff7 with
  `--write`). A plain pass of -2:2 couldn't be the gate, as main doesn't have it: 4e6f60 is -2 +0, 52fe10 -1 +2,
  55a780 -0 +1 and 5f8180 -2 +1. A pull request may widen a window. One that narrows a window by the maintainer's ruling
  writes the file again in the same pull request.
- **The gate's first catch:** the file was measured first on 94947346d, where Stats 55a780 was -2 +2. Rebased onto
  b9529eff7, `--check` failed with `55a780 has -0 +1, narrower than config/count-windows.csv's -2 +2`. The cause is
  #4431 (fpc, the seventh and eighth precompiled headers, with Stats' NumMenusInUse), which landed in between. Stats
  now has no room downward and one symbol upward. The file is re-measured on b9529eff7.
- **The two gates the public zip didn't cover:**
  - `check-relocation.py` reads `deps/compact/gta_sa_compact.exe`, a game file nothing downloads. The job copies
    `build/gta_sa_original.exe` there once it has matched its sha256, so it's the same file.
  - `link7.py` copied `deps/vc7/LIB/LIBCMT.PDB`, which `package-deps.py` leaves out of the zip (`.pdb`). So report's
    LINK 7 steps had always failed on the runners, hidden by `continue-on-error`. It's now copied only if it's there,
    and `--check` passes without it: exit 0, the same LIBCMT toupper/tolower lines as with it.
- **Gone:**
  - `tools/ci-slot.sh`: the 8 GB container's build slots;
  - `tools/setup-nix-portable.sh`: rootless Nix on the container;
  - `tools/ci-pr-files.py`, and `securom_bytes.problems`, which only it called: it copied a pull request's data into
    main's checkout for `pull_request_target`;
  - the `TOOLS_URL` / `TOOLS_USER` / `TOOLS_PASSWORD` steps.
- **No secrets.** `report.yml` never held decompilati.onl's key: the site's GitHub App fetches the `compact_report`
  artifact. The key is only used by `tools/post-report.py`, from `~/.config/gtasa-pc-key` on a maintainer's computer.

## Checked here

- A clean clone of main, outside devenv: `env -i` with a fresh `HOME`, `/run/current-system/sw/bin` only and an empty
  `GTASA_OBJ_CACHE`. The public zip was fetched with `curl` (its sha256 checked) and the workflow's steps run through
  `nix-shell nix/ci-shell.nix`:
  - unzip: 31 s, with the shell's first fetch;
  - `build.py`: `matches` in 316 s, cold, on 24 cores;
  - `try-func.py --all`: `0 failed`, 29 s;
  - `build.py --nonmatching --link-only`: `built`, 91 s;
  - `report.py --summary`: 2 s;
  - with `deps/compact/` copied and no LIBCMT.PDB: `check-relocation.py` exit 0 in 90 s, `link7.py --nonmatching
    --check` exit 0 in 19 s, and `count-windows.py --shifts -2:2` in about 2 minutes (`--jobs 2`).
- The cold object cache came to 23 MB, so it needs no pruning.
- The three YAML files parse (PyYAML). actionlint isn't installed here and wasn't fetched.
- **Unconfirmed until the first real run:** GitHub's runners themselves. On 4 cores the cold build should take several
  times the 316 s here, well inside 75 minutes. The whole gate set took about 12 minutes here, cold, on 24 cores.

## What the first run has to show

1. "Nix shell" prints wine 11.0, GNU ld 2.46 and Python 3.14.
2. "Fetch the toolchain" passes its sha256 check with no secret.
3. "Build and compare" ends in `matches`, and try-func in `0 failed`.
4. On `main`, "Save the object cache" saves an entry of about 25 MB.
5. The next run's "Restore the object cache" restores it, and `build.py` says most objects came from the cache.
6. decompilati.onl imports `compact_report` as before.
7. On a pull request, `gates` passes every step, and a docs-only one reports `gates` as a success, with no build.
