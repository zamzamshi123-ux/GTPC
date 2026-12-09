# A `push eax; jmp; push 0` before one call is two call sites, not a ternary

Family: flow

**Symptom:** the original tests a pointer, then pushes either it or a literal 0 ahead of a single call, followed by one
shared tail: `test eax, eax; ...; je L; push eax; jmp C; L: push 0; C: call ...`. Typing that as a ternary argument
(`f(p ? p : NULL, ...)`) doesn't give the branch, because cl folds `p ? p : NULL` to `p` and pushes it straight. A single
call inside an `if`/`else` copy-only split (`if (p) f(p, ...); else f(NULL, ...);` with one shared rest) doesn't give it
either: it keeps two calls.

**Try:** two complete copies of the call and everything after it, one on each path. cl cross-jumps them from the call
on, so only the pushed argument stays apart, and on the NULL path it pushes the 0 it knows. Fallthrough after
`if (p) { ...; return x; }`, an `else`, `while (p) { ...; return x; }`, NULL or `p` as the argument, re-reading `*pp`
instead of a local, and one `return` after an `if`/`else` that each make the call and the write all compile the same. So
the bytes don't say which of these the source used (5d8cd0, `pluginEnvMatStreamWriteCB`, #2390). Testing `!p` first
changes the layout: `jne` and `push eax` on both paths, one byte short.
