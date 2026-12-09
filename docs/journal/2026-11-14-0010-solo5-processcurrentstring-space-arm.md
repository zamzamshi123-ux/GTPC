# 2026-11-14: solo5, CFont::ProcessCurrentString's space arm (#304)

## Done

- A scan of the ranked game drafts' diffs for byte registers the original clears or tests and ours doesn't (the
  pattern that matched 690fc0 in #2339) picked out `CFont::ProcessCurrentString` (71a220).
- **71a220 closer (766 -> 756 bytes, 34 -> 33 masked instructions), still a draft.** After a word, the original pushes
  0 for GetCharacterSize and steps past the space with no test: PC's text is `GetCharacterSize(0); pNewStringChars++;`,
  where Android's `*pNewStringChars - ' '` and `if (*pNewStringChars == ' ')` belong to its Japanese arm. GetNextSpace
  only stops at ' ', '\0' and '~', and the two others are tested first, so the forms do the same.
- What's left is read off the allocator log: FirstWord has weight 0 and only ecx and edx free when it's coloured, after
  the cached Details.Centre range has taken ebx across the calls; the original has FirstWord in bl and Centre in cl,
  reloaded after each call. bool, an earlier initialiser and a guard round the loop don't move it.

## Next

- What gives FirstWord a positive weight: the original's two tests of `*pNewStringChars` on the way into the loop
  (the second after `push edi`) are the one structural difference left in the entry.
