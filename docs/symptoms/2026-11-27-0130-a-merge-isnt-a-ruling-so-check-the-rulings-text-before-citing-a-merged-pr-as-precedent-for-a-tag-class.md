# A merge isn't a ruling, so check the ruling's text before citing a merged PR as precedent for a tag class

Family: tools

**Symptom:** a pass lands a form untagged on a class's footing (K, U, T ...) and cites an earlier merged PR that did
the same, as if the merge had accepted the class. Round 8: h0's #4211 put three `if (0)` emission holds on "class
K's footing" and asked the maintainer in the PR whether K reached that far. Almamu merged it (2026-11-27 00:33Z)
with no reply to the question. hla's #4215 then landed four more, each commented "as pathfind.cpp's CheckGrid is
(#4211)" (TxdLoad.cpp's, Shadows.cpp's and glass.cpp's comments as #4215 merged them, ad26394ef), and its PR body said "as #4211's CheckGrid and
DebugShowRange". It merged at 01:03Z. aud90's audit, meanwhile, found that K as written doesn't cover any of the seven
([11-27-0130's K limits](2026-11-27-0130-class-k-needs-proof-in-the-functions-own-bytes-or-a-use-only-emitted-artifact-and-emission-order-alone-isnt-that-proof-as-k-is-written.md)),
and #4217 had to tag all seven FAKEMATCH (#4216) after the fact.

**Try:** before relying on a class, quote the ruling that sets it, not a PR that used it.
- The rulings are the maintainer's comments on #3296 (and the issue a ruling names) and CONTRIBUTING.md's lines. A
  merge says the gates passed and the maintainer took the PR, not that a question in it was answered. A question asked
  in a PR is answered only by a reply.
- Cite the ruling's comment id and quote it, then say how the site meets each part of it (for K: what in the PC binary
  proves the code, and that mobile compiled it out or the code is PC-only).
- Where the only footing is an earlier PR, tag the form and ask, as aud90's MAINTAINER-PENDING note now says for these:
  guessed dead-code stand-ins that hold emission order get FAKEMATCH (#4216) unless the maintainer extends K.
- An audit of the first PR has to finish before a second PR builds on it. hla cited #4211 while aud90's audit of it
  was still running. aud90's verdict reached #4215 at 01:00Z (comment 7206937793), three minutes before #4215 merged
  untagged.

The same goes for a PR whose comment says "accepted" without a ruling behind it: the comment is not the evidence.
