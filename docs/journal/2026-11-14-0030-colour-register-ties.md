# 2026-11-14: colour, register-allocation ties read off the colour log

## Done

- **CCustomCarEnvMapPipeline::pluginEnvAtmCopyConstructorCB (5d9780) and pluginEnvMatCopyConstructorCB (5d9600)
  match**: New()'s result in a local of its own (pDstData's priority falls below the parameters', so its edi
  preference keeps them out of edi), with Android's pointer locals and an early return on a NULL source (5d9600's
  dstObject then wins the tie with offsetInObject). Symptom 2026-11-13-1331 extended.
- **CStreamedScripts::ReadStreamedScriptData (470750) and CTheScripts::ReadObjectNamesFromScript (486720) are dual**:
  the header's words read straight through the program counter instead of ReadInt32FromScript (symptom of this time).
- Notes added, no change: 6098f0 (subtraction forms and inline wrappers for the motion-group sum), 5d8cd0 (seven more
  forms of the select in the argument).

## Learned

- Reading the colour log for the ranges a register swap involves and working out the priority, the preference or the
  order that has to change, then looking for the source form that does it, took minutes per function once the log was
  set up: each fix was the first or second family of forms tried.
- A call's result stored straight into the variable that already holds a loaded value merges the two into one range
  with both priorities; a local of its own for the result splits them.
- An inline's return local can be a live range where the same read written in place is only a temporary: worth
  checking for other script-reader drafts whose registers differ.
- `order` ties in the allocator go to the higher `order` here (pSrcData 7 before dstObject 6, offsetInObject 9 before
  dstObject 6 at prio 30, dstObject 10 before offsetInObject 9).
