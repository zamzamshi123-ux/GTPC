# 2026-11-06: A wineserver that outlives each tool

**Done:** `tools/vc7.py` keeps the prefix's wineserver running for 300 s after its last client and starts wine's services up
front, once per process, before the first tool.

**Learned:**

- Most of a wine tool run's time was the server's start and stop: about 4.6 s per `cl` against 0.1 s once it lingers. On `main`
  that was 247 of the 267 s of `build.py --link-only`, with 53 files in `src/`, and growing with each one.
- The services wine starts with its first program live as long as the server. Started from inside a tool whose output is
  captured, they keep its pipe open and the call never returns, so they're started first with no output.

- With the server kept, compiling all of `src/` from an empty compile cache took about 8 s one file at a time and 2 s with
  `vc7.JOBS` at once, so `build.py --link-only` went from 28 s to 22 s, most of what's left being `ld`. `try-func.py --all`
  from an empty cache took 12 s.

**Decided:** the server in `vc7.py`, and `build.compile_sources()` to compile `src/` with `vc7.JOBS` threads, for the link and
for `try-func.py --all`, whose loop then finds each object in the compile cache. Its output keeps its order.

**Next:** see how much `verify` gains on the runners, where every pull request rebuilds `src/`.
