# New symptoms

Findings for the symptom tables in [decompiling.md](../decompiling.md#symptoms) that haven't been folded into them yet: one
file per finding, so that pull requests don't all append to the same table.

- Anything new goes here, not in `decompiling.md`: compiler behaviour, techniques, facts about the game or the tools. Only
  write what you saw happen, with the function or code that shows it.
- Check the tables and this folder first. If a finding is already here, extend its file. If one in the tables turns out to
  be wrong, add a file saying so.
- Name the file after the time and the symptom, taking the time from `date -u +%Y-%m-%d-%H%M`, never one you work out, so
  the folder sorts by date: `2026-11-06-0912-swapped-float-operands.md`.
- Write it as a `Family:` line and two short paragraphs:

  ```markdown
  # Swapped float operands

  Family: floats

  **Symptom:** what the difference looks like.

  **Try:** what fixed it, with the function where it did.
  ```

  For a fact or a technique, the symptom is what you'd see when you need it and the try is what to do about it.

  `Family` is required, and names the table the finding belongs to: `flow` (conditions, switches and branch layout),
  `order` (statement and expression order), `calls` (calls and inlining), `loops`, `floats`, `locals` (registers, locals and
  the stack frame), `classes` (classes, vtables and exception handling), `data` (globals and constants), `game` (what the
  code does), or `tools` (the build, the tools and the toolchain).
- A maintainer runs `tools/foldsymptoms.py` now and then (past ~20 staged files, say) as one pull request: it appends each
  file as a row at the end of its family's table, oldest first, lists it below and deletes it (`--dry-run` shows what it
  would do).

Search both: `grep -ri <word> docs/decompiling.md docs/symptoms`.

## Folded by hand

The findings of 2026-11-13 and 2026-11-14, and the long write-ups of the compiler's passes since (fold1, 2026-11-15),
were folded into the sections of `decompiling.md` they belong to by hand, as prose rather than table rows, and their
files were kept: each has a `Folded into docs/decompiling.md#<section>` line
(or `Superseded by ...`) under its title. Files without that line weren't folded, as they're open, unconfirmed or one
function's (the list is in [the journal](../journal/2026-11-14-0918-solo42-fold-symptoms.md)). `foldsymptoms.py` leaves out
a file with that line as the first under its title, and keeps it.

## Folded files

Each of these is now a row of the table named beside it:

| File | Section |
|---|---|
| `2026-11-06-1124-functions-are-padded-to-16-bytes.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1211-android-char-is-unsigned-and-ours-is-signed.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-1211-no-long-long-in-this-compiler.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1328-androids-source-can-be-shaped-by-its-compiler.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-1340-androids-vtables-can-have-more-than-this-build.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-06-1353-a-load-ahead-of-the-branch-that-needs-it.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-1353-unreferenced-getters-between-files.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-1407-placeholders-follow-androids-file-order.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-1407-static-callees-still-in-asm.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-1408-overloaded-virtuals-go-in-reverse.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-06-1409-stubs-keep-androids-file-order.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-1417-a-label-can-sit-before-the-array-it-names.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-06-1420-memorymgr-takes-an-extra-argument.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-1421-collision-vertices-are-compressed-here.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-1421-functions-with-no-references-at-all.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-1426-a-float-comparison-loads-its-left-operand-first.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-1426-a-global-without-its-class-in-its-label.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1426-hud-colours-differ-from-android.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-1426-inline-empty-constructor-gives-vector-iterator.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-06-1428-used-inlines-are-emitted-before-the-file-that-uses-them.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-1431-accepting-a-caller-after-its-callees-writes-self-aliases.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1431-division-by-a-constant-becomes-a-multiply.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-1431-pc-pipeline-plugin-only-reads.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-1431-static-functions-cant-be-placed.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1431-static-globals-break-the-link-with-rw-headers.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1431-the-comparison-constant-shows-the-operator.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-1436-early-returns-come-out-as-an-if-around-the-body.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-1437-a-global-label-that-isnt-androids-fails-the-name-check.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-06-1437-collision-vectors-are-compressed-here.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-1444-new-char-array-calls-plain-operator-new.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-1445-inline-copies-open-their-object.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-06-1445-test-of-xor-from-shifted-fields.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-1449-a-returned-bool-comparison-goes-through-cl.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-1449-array-new-of-a-struct-calls-operator-new.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-1449-new-array-of-pod-calls-scalar-new.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-1449-stores-follow-source-order.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-06-1451-if-else-blocks-come-in-source-order.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-1451-initialisation-order-shows-in-the-prologue.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-06-1451-zero-held-in-a-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-1509-a-9044-stamped-renderware-object-can-match.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1509-c-names-are-not-checked-against-labels.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1514-renderwares-compiler-inlines-one-level-of-recursion.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-1519-androids-renderware-platform-code-is-opengl.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-1523-inline-functions-are-only-emitted-where-theyre-used.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-06-1549-a-c-global-cant-share-its-asm-labels-name.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1549-registers-saved-after-an-early-return.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-1549-renderwares-compiler-saves-registers-and-returns-differently.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-1552-cl-13-inlines-a-call-only-in-a-loop.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-1552-the-sdks-rwcore-lib-has-the-games-renderware-bytes.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1554-one-return-for-both-arms-keeps-the-push-in-the-prologue.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-1554-renderwares-compiler-inlines-what-cl-wont.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-1554-rwerror-isnt-in-the-sdk-headers.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1601-a-c-definition-with-the-labels-own-name.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1601-a-draft-can-fail-try-func-all.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1601-a-member-loaded-and-multiplied-by-the-variable.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-1601-an-expression-argument-stops-auto-inlining.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-1601-length-le-0-and-not-length-gt-0.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-1628-pcs-renderware-isnt-androids.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-1628-renderwares-compiler-keeps-locals-in-argument-slots.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-1629-a-chained-assignment-stores-right-to-left.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-06-1629-a-result-local-set-before-the-test.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-1629-accepting-after-a-failed-link-writes-offset-aliases.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1629-check-relocation-loses-track-in-a-run-of-compiled-functions.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1642-a-byte-of-a-shifted-word-loaded-with-xor-and-mov-cl.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-1642-a-float-argument-stored-after-a-load-goes-through-an-integer-register.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-1642-renderwares-compiler-copies-st0-before-storing-it.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-1644-a-stack-read-with-no-write-is-an-uninitialised-local.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-1652-an-unsigned-count-greater-than-zero-is-jbe.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-1654-cl-keeps-a-local-in-an-argument-slot-only-after-an-expression.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-1707-a-sum-written-into-both-arms-of-a-ternary.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-06-1707-an-inlined-helpers-shape-decides-its-rwerror-slots.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-1737-a-constant-ternary-argument-is-branchless.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-1737-a-local-for-a-size-used-twice.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-1737-cl-unrolls-a-two-iteration-loop.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-06-1737-pcs-native-stream-functions-are-in-native-obj.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-1740-a-c-functions-siblings-collide-until-accepted.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1740-a-draft-can-fail-the-functions-that-match.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1740-a-failure-return-at-the-end.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-1740-an-inlined-helper-indexes-again-instead-of-a-local.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-1747-a-file-wide-draft-run-demotes-accepted-functions.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1747-cl-reverses-two-struct-copies-in-a-row.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-06-1747-inline-a-function-whose-own-copy-cant-match.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-1803-an-unsigned-byte-greater-than-zero-gives-jbe.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-1803-centity-is-0x38-bytes-with-32-bits-of-flags.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-06-1803-funclets-of-a-file-with-rw-headers-break-the-link.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1805-a-drafts-wrong-targets-fail-other-files.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1805-comparing-a-whole-sdk-object-with-the-game.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1805-renderwares-compiler-doesnt-merge-identical-tails.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-1808-a-function-label-spelt-unlike-androids-source.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-1819-renderwares-compiler-inlines-strlen-as-repne-scasb.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-1819-storing-the-tested-value-gives-cmp-eax-edi.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2004-limits-the-tools-no-longer-have.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2039-a-returned-bool-can-be-a-flag-that-starts-false.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2039-an-inlined-dot-products-terms-come-out-in-another-order.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-2039-building-natively-on-windows.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2056-cl-gives-a-static-function-registers-for-arguments.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-2056-one-functions-csv-row-can-hold-two-functions.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2056-renderwares-180-over-pi-is-one-ulp-higher.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-06-2101-a-switch-gives-sub-and-je.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2101-accept-writes-offset-aliases-for-compiled-callees.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2101-renderwares-compiler-hoists-a-load-common-to-both-arms.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-2101-the-frustum-closest-flags-take-the-sign-bit.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-2116-a-fresh-wineserver-per-tool-costs-seconds.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2117-a-switch-on-a-tag-can-go-through-a-version-first.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2117-an-alias-to-a-compiled-functions-label-gets-an-offset.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2118-cphysical-is-0x138-bytes-and-cobject-0x17c.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-06-2135-cheat-enum-this-build.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-2137-a-header-inline-checked-with-a-throwaway-caller.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2147-a-sign-bit-test-held-in-a-register.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-06-2147-two-nested-ifs-and-not-one-and.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2148-a-call-before-branches-may-be-hoisted-from-them.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2148-a-constant-is-only-folded-into-a-division-on-its-right.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-2149-a-global-made-static-after-accepting-needs-its-alias.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2149-an-integer-comparison-loads-its-left-operand-first.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-06-2149-an-unfolded-constant-expression-is-a-const-global.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-06-2149-pcs-world-objects-keep-a-frame-count-of-their-own.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-2149-renderwares-compiler-adds-a-plugin-offset-once.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2150-a-float-left-on-the-stack-past-its-last-use.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-2154-android-constants-that-are-data-here.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-06-2155-max-0-is-cmaths-max.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-2155-three-floats-going-up-the-stack-are-a-cvector.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2201-a-float-temporary-changes-when-the-load-happens.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-06-2202-a-drafts-static-helper-left-uninlined-breaks-the-nonmatching-link.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2202-a-test-before-a-loop-that-tests-again.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2202-cl-wont-inline-a-small-static-with-a-pointer-difference.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-2205-a-label-ld-reads-as-a-hex-number.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2213-a-local-copy-of-a-parameter-loads-before-the-loop-test.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2213-an-int-test-with-jl-then-je-is-less-or-equal.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2216-a-global-array-with-a-constructor-can-overflow-bss.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2216-a-switch-with-no-default-leaves-its-local-in-an-argument-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2216-a-tested-bit-that-shifts-a-byte-is-a-bit-field-through-a-bool.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-06-2229-pcs-save-slots-are-eight-byte-strings.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-2231-renderwares-inlining-limit-looks-higher.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-2237-a-static-function-only-a-draft-calls-isnt-compiled.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2237-accepting-a-call-to-an-accepted-c-function-writes-an-offset-alias.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2237-the-sdk-objects-name-the-sub-functions-between-their-members.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2240-objects-copied-from-another-checkout-hide-a-renamed-label.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2245-a-clamp-as-min-then-max.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-2246-a-block-puts-an-out-local-in-a-dead-parameters-home.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2246-a-destructors-members-count-down-its-states.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-06-2246-a-jump-tables-blocks-follow-the-source.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2246-a-local-only-shifts-registers-if-it-survives.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2246-a-result-local-before-a-switch-loads-ahead-of-the-table.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2246-a-second-integer-zero-goes-through-a-register.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-06-2246-a-store-between-test-and-jump.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-06-2246-a-table-can-keep-cases-that-go-to-the-default.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2246-accumulators-get-registers-in-update-order.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2246-an-inlined-calls-arguments-load-before-its-object.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-06-2246-an-unsigned-to-float-conversion-tests-the-sign.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-2246-arms-that-differ-in-a-constant.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2246-big-frames-sort-slots-by-more-than-size.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2246-dead-locals-flip-a-commutative-float-operand.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-2246-disjoint-block-scopes-share-a-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2246-eh-states-number-objects-as-they-are-built.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-06-2246-fabs-and-sqrt-make-a-float-expression-double.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-2246-float-comparisons-by-flag-test.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-2246-how-a-first-empty-case-ends-decides-the-table.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2246-one-shared-case-body-is-a-range-compare.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2246-or-return-moves-the-block-to-the-end.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2246-scratch-registers-rotate-through-a-function.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2246-slot-references-are-counted-before-merging.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2246-slots-ignore-declaration-order.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2246-small-exits-are-copied-into-each-jump.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2246-stdvector-erase-keeps-the-store-ahead-of-the-pops.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-06-2246-the-block-falling-into-a-join-keeps-the-tail.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2246-the-case-laid-out-last-keeps-the-tail.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2246-the-last-definition-decides-which-static-keeps-the-stack.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-2246-the-nesting-of-a-call-decides-its-inlining.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-2246-two-divides-by-one-value-share-a-reciprocal.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-2246-vtable-loads-alternate-eax-and-edx.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-2246-what-a-call-pushes-sets-its-inlining-cost.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-2252-a-byte-return-gives-mov-al-and-a-bool-mov-eax.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-06-2252-a-static-function-only-drafts-call-cant-be-accepted.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2252-an-androids-bool-compared-with-true-is-a-plain-test.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2252-cl-folds-a-test-that-stores-null-when-null.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2252-cl-inlines-a-recursive-call-inside-a-loop.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-2252-float-not-greater-continue.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-2252-functions-filed-under-baim3d-are-baframes.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-2255-a-returned-pointer-or-null-is-branchless.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2255-cl-inlines-a-big-function-the-sdk-calls.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-2255-movsx-char-table.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-06-2257-a-static-only-drafts-call-is-dropped.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2259-a-pointer-local-for-a-block-takes-a-stack-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2259-cl-doesnt-reload-a-static-whose-address-isnt-taken.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-06-2259-pool-delete-lea-operands.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2304-a-flush-loop-copies-the-node-before-stepping.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-06-2304-a-ternary-in-an-argument-against-two-calls-that-merged.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2304-always-true-if-stops-an-inline.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-2304-an-ida-label-starting-with-a-dollar-gets-an-underscore-alias.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2304-animblendsequence-flags-are-read-as-bitfields-and-set-as-a-word.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-06-2304-furniture-labels-swapped.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-2310-defined-object-array-grows-bss.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2312-a-switch-over-consecutive-cases-becomes-a-range-check.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2313-a-new-with-no-exception-handling.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-06-2313-rtaniminterpolatorinfo-has-a-field-the-rw36-header-doesnt.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-2314-constant-index-aliases-to-the-wrong-label.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2314-two-negated-conditions-for-either-pair.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2315-a-byte-mask-is-and-where-a-cast-is-mov-al.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-06-2315-a-countdown-copy-loop-is-while-i-minus-minus.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-06-2319-a-switch-weighs-a-call-more-than-an-if-chain.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-2320-crt-xcu-moves-bss.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2320-one-loop-filling-two-arrays-gives-two-rep-stosd.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-06-2320-pcs-cfont-text-is-8-bit-and-setscale-takes-two-floats.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-2323-a-sum-in-two-statements-keeps-its-order.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-06-2323-a-written-out-level-of-recursion-inlines-twice.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-2323-cl-unrolls-an-eight-iteration-loop-without-calls.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-06-2323-copying-an-argument-frees-its-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2323-rpuvanim-lib-is-four-objects.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-2323-the-sdks-rtanim-h-lacks-anim-key-frame-size.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-06-2325-a-defined-global-with-a-destructor-breaks-the-link.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2326-androids-switch-is-an-if-chain.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2326-vector-deleting-destructor-needs-new-header.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-06-2329-a-static-android-optimised-away.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-06-2330-rounding-up-with-shifts-folds-and-with-division-doesnt.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-06-2331-long-je-in-reach-of-a-short-one.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2331-uninitialised-local-loads-an-argument-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2334-a-helper-taking-arguments-in-ebx-and-edi-is-a-static.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-2335-bool-return-of-an-int-gives-test-setne.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-06-2336-a-loop-that-steps-at-its-end-steps-before-the-branch-too.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-06-2336-a-temporary-passes-the-constructors-eax.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2338-a-byte-compared-with-minus-one-is-kept.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2338-furniture-constructor-labels-swapped.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-2338-greater-than-minus-one-and-not-ge-zero.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2348-a-call-in-an-argument-is-made-after-the-other-pushes.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-06-2348-a-zeroing-inline-constructor-on-a-bss-global-has-no-initialiser.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-06-2348-delete-array-needs-new-in-the-file.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-2348-identical-arms-on-a-constant-index-stay-separate.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2348-inline-copies-come-out-in-declaration-order.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-06-2348-pcs-building-renderer-skips-the-prelit-flag-test.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-2348-pcs-key-tables-are-androids-codes-cut-to-a-byte.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-06-2348-pool-flag-reads-have-two-register-orders.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2348-vector-iterator-needs-a-destructor.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-06-2349-a-float-or-chain-puts-its-else-first.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2355-a-second-name-for-one-member-stops-cse.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-06-2357-a-clamp-that-tests-twice-is-min-of-max.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-2357-a-float-off-by-one-bit-is-a-folded-product.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-06-2357-a-small-arm-parked-after-the-next-jmp.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-06-2357-rdata-floats-twice-are-file-static-consts.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-06-2358-some-of-the-original-isnt-what-cl-emits.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-06-2359-the-skin-plugins-d3d9-code-is-two-sdk-objects.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0000-a-null-test-of-getweapon-that-android-doesnt-have.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0001-cmp-ax-two-encodings.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0002-a-load-before-a-jump-into-merged-call-copies.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0002-dead-lea-from-an-inline-getter.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0002-min-as-a-macro-keeps-one-copy-of-its-expression.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0006-an-if-around-a-float-against-a-ternary.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0009-a-label-naming-another-function-needs-the-callee-accepted.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0011-a-vtable-entry-with-a-name-of-another-class.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0012-an-inline-getter-moves-a-constant-after-the-next-factor.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0015-an-aligned-global-gives-its-users-an-ebp-frame.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0015-libjpegs-d3dx-labels-are-cdecl.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0017-pool-getindex-adds-and-its-flags-address-turns-round.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0017-vehicle-sizes-from-operator-new.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0019-a-pool-getat-has-no-negative-test-here.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0023-a-reference-to-a-draft-gets-no-alias.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0024-a-call-to-another-files-draft-gets-no-alias.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0024-a-file-static-divisor-becomes-one-reciprocal.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0024-a-loop-test-true-on-entry-is-a-break-at-the-top.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-0024-a-static-const-float-is-a-load.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0024-try-func-compares-against-the-last-build.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0029-an-inlined-bool-call-puts-the-failure-first.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0031-a-base-classs-inline-virtuals-come-out-with-the-first-vtable.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0031-a-draft-an-accepted-function-inlines-stays-out-of-ifdef.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0031-cpool-isvalidptr-is-an-if.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0033-a-macro-min-with-a-global-next-doesnt-copy-propagate.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0034-a-dead-pointer-for-a-fourth-byte-is-a-self-assignment.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-0034-a-local-keeps-the-fld-fstp-of-a-max.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0034-a-loops-pointer-offset-moves-with-unrelated-expressions.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-0034-bitfields-assigned-together-merge-into-one-byte-write.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0034-if-return-true-keeps-an-index-out-of-the-multiply.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-0036-global-objects-with-constructors-link-now.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0036-killing-a-build-leaves-its-assemblers-running.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0037-a-global-only-a-draft-uses-grows-bss.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0037-a-zero-default-before-an-if-is-stored-first.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0037-equals-true-is-mov-eax-1-and-cmp.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0041-a-complementary-else-if-merges-identical-tails.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0041-a-constant-times-an-inlines-division-folds-from-either-side.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0041-a-local-used-in-both-branches-keeps-temporaries-out-of-its-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0041-n-minus-one-times-ten-plus-one.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-0043-a-low-bits-test-is-and-not-a-signed-remainder.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0043-a-subtracted-size-kept-as-its-own-value.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-0043-an-or-of-two-flag-tests-is-two-byte-tests.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0045-a-drafts-address-gets-no-alias.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0045-a-function-label-android-gave-the-wrong-neighbour.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0045-a-locals-signedness-swaps-base-and-index-elsewhere.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0045-a-short-against-minus-one-in-ax-is-66-3d.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0045-ecx-stays-live-across-a-call-to-an-earlier-function-in-the-file.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0046-delete-without-its-own-null-test.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0049-androids-num2deffects-gives-the-originals-registers.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0049-clumpmodelinfos-inlines-are-filed-under-basemodelinfo.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0049-parentheses-keep-a-float-sums-order.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0050-cmaths-pow-and-log10-keep-a-call-out-of-the-schedule.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0051-an-unused-class-local-fixed-a-float-expression.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0051-functions-csv-puts-cutscenecamera-in-cutsceneobject.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0051-junk-after-a-ret-goes-with-short-loop-padding.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0051-n-times-ten-plus-one-is-not-n-times-ten-minus-nine.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0053-a-static-called-with-registers-pins-its-callers-file.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0054-a-divide-then-multiply-by-constants-folds-into-one.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0054-an-early-null-return-is-xor-where-an-if-block-falls-through.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0057-a-getters-byte-shift-can-be-shift-not-mask.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0057-swapping-a-sums-operands-keeps-the-other-float-on-the-stack.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0105-a-global-in-data-means-a-static-local.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0105-a-statement-break-stops-constants-folding.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0105-return-shape-moves-the-pushes.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0108-setcc-al-with-no-xor-is-a-byte-return.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0109-a-callee-earlier-in-the-file-changes-what-survives-a-call.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0109-a-float-in-st0-across-a-branch-is-a-second-local.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0109-a-switchs-case-order-can-be-read-from-the-table.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0113-renderware-unknown-is-rpanisot-and-baclump.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0118-a-null-test-of-a-helper-that-cant-fail.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0118-a-recursive-static-inlines-one-level-on-its-own.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0118-an-sdk-object-can-be-another-version-of-the-file.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0119-a-caller-needs-its-callee-in-the-file.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0119-a-division-keeps-a-float-constant-apart.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0119-a-ternary-reuses-the-argument-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0130-try-func-wont-compare-against-a-build-that-doesnt-match.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0134-a-done-flag-loop-is-a-do-while-on-both-tests.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-0134-deleting-destructors-with-no-callers-come-from-new-and-delete.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0136-a-long-push-of-a-small-constant-isnt-cl.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0136-a-near-jump-that-would-fit-short.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0136-a-store-in-both-arms-moves-a-register-save.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0136-indexing-the-array-again-orders-the-address.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-0136-or-of-two-returns-keeps-the-branches.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0136-zero-then-if-set-keeps-the-branch.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0140-an-unreferenced-inline-can-come-from-the-next-file.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0140-this-build-has-no-pump-while-loading-animations.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0142-a-preset-result-and-break-gives-the-early-mov-eax.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0142-a-repeated-assignment-moves-a-store.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-0142-a-static-function-can-take-an-argument-in-eax.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0142-accessors-on-a-bitfield-read-a-byte.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0142-an-if-around-a-do-keeps-a-callee-out-of-line.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0142-an-inline-copy-calls-what-its-inlined-form-inlines.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0142-ida-plugin-callback-labels-fail-the-name-check.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0146-a-case-the-default-covers-makes-a-jump-table.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0146-a-row-copy-indexed-on-both-sides-is-two-cursors.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-0146-bytes-packed-with-shifts-are-an-explicit-uint32.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0149-a-cast-pointer-local-moves-a-reload-to-eax.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0149-a-result-local-with-break-tests-the-count-after-zeroing.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0149-accept-misses-the-wrong-operator-new.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0149-eventgroups-used-inlines-sit-before-its-constructor.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0149-flag-declaration-order-decides-the-zero-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0149-pool-flush-and-deleting-destructor-come-with-delete.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0149-the-same-assignment-in-both-arms-moves-a-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0206-a-function-calling-one-defined-later-is-emitted-after-it.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0206-a-label-of-the-wrong-function.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0206-a-static-array-written-at-several-offsets-fails-the-data-check.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0206-float-constants-folded-across-a-scale.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0206-labels-that-disagree-with-the-source.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0227-an-int-and-an-unsigned-converted-apart-before-adding.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0227-cl-emits-esp-plus-0-with-a-displacement-byte.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0233-a-call-in-each-branch-merges-the-stack-adjustment.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0233-a-one-character-initialiser-zero-fills-from-the-second-byte.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0233-a-partial-initialiser-zeroes-the-rest-from-another-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0233-four-pointer-increments-copy-through-two-pointer-pairs.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-0236-accepting-a-call-to-another-files-draft-writes-no-alias.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0236-cl-shares-a-volatile-locals-slot-with-a-later-local.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0236-the-chunk-after-rtbmp-is-five-sdk-objects.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0240-a-constant-times-an-inline-division-is-folded.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0240-a-sum-of-squares-loads-in-member-order.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0240-an-else-arm-laid-out-after-a-later-switch.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0240-fxch-fstp-against-fstp-st1-for-a-dead-value.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0240-randomf-gets-a-second-label.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0250-a-float-initialised-at-its-declaration-is-loaded-first.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0250-assignment-order-decides-which-float-stays-on-the-x87-stack.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0254-a-compound-multiply-loads-its-target-first.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0254-a-negated-inline-bool-returned-gives-sete.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0254-a-nested-min-into-a-global-needs-a-local.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0254-both-dot-products-swap-together.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0254-three-early-returns-save-ebx-after-them.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0254-xor-between-two-bools-is-a-caret.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0259-a-byte-table-slot-for-cases-that-equal-the-default.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0302-a-constant-times-the-scaled-screen-stays-two-multiplications.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0303-memset-or-loop-moves-the-inliners-weight.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0303-new-header-removes-the-eh-frame-of-member-destructors.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0310-a-draft-outside-nonmatching-keeps-its-inlines-emitted.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0310-a-loop-counted-by-a-short-gets-a-down-counter.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-0310-a-second-copy-of-a-float-constant-is-a-const-float.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0310-epilogue-copied-into-a-break.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0310-min-and-abs-have-labels-from-android-too.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0311-cls-listing-order-tells-identical-functions-apart.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0314-a-flag-set-before-a-loop-stays-on-the-stack.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0315-a-sum-of-members-ignores-the-order-in-the-source.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-0316-an-ftol-in-each-arm-means-the-statement-is-in-each-arm.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0317-a-constant-times-a-bracketed-division-keeps-both-multiplications.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0317-a-flag-androids-code-tests-once-scopes-its-locals.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0317-a-real-constant-first-used-in-a-file-sits-with-its-data.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0317-a-reference-to-an-array-element-changes-the-registers.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0317-an-inline-getter-reads-its-global-before-a-call.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-0317-declaring-then-assigning-a-vector-gives-a-temporary.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0322-a-call-to-a-function-defined-earlier-keeps-ecx.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0322-a-dead-load-before-a-constant-is-an-if-with-equal-arms.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0322-try-func-compares-against-the-last-build.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0323-a-callee-with-another-label-needs-a-build.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0323-an-unset-local-can-share-a-switchs-result.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0325-without-new-header-new-array-calls-plain-new.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0326-an-or-of-conditions-spilled-a-flag-that-nested-ifs-kept-in-a-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0340-a-16-bit-loop-counter-stops-unrolling.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-0340-static-key-state-read-through-getpad-calls-it-each-time.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0343-placeholder-vtable-labels-fail-the-name-check.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0346-a-product-of-two-locals-and-a-member-takes-the-locals-first.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0346-an-array-of-a-class-emits-its-implicit-constructor.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0346-pc-calls-an-out-of-line-transformintoworldspace.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0346-pc-has-one-coronas-lights-mult.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0348-one-load-through-a-copy-rw-compiler.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-0351-a-copy-loop-padded-to-16-that-the-original-isnt.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-0351-a-zero-displacement-byte-on-esp.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0354-local-structs-constructors-are-emitted-out-of-line.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0359-a-class-with-a-constructor-reaches-a-register-by-assignment.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0359-six-nops-as-loop-padding.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0359-testing-a-flag-apart-moves-a-call-up-a-level.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0400-an-inlined-switch-keeps-its-eh-states.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0401-a-const-static-read-from-memory-is-defined-later.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0403-an-unset-local-reads-a-stack-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0405-an-android-label-can-sit-on-the-wrong-function.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0405-clouds-tables-are-writable-data.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0405-entryexits-swaps-and-padding.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0405-renderonexlusprite-takes-thirteen-arguments.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0405-two-forms-of-the-integer-random-range.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0407-a-callee-defined-above-changes-the-caller.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0407-one-value-in-two-stack-slots-is-two-variables.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0407-parentheses-keep-a-reciprocal-product-together.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0407-the-original-has-a-float-constant-twice.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0413-a-count-in-an-argument-slot-from-a-local-element.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0413-a-refcount-sunk-past-an-inlined-function.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-0418-a-draft-that-others-inline-stays-out-of-ifdef.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0418-getters-can-pass-and-still-fail-the-build.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0418-the-neg-of-an-int-before-a-float-add-goes-away.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0419-a-named-local-for-one-table-read-moves-the-others.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0420-self-assignment-of-a-member-is-dropped.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0424-cl-divides-before-multiplying-a-constant-unless-parenthesised.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0427-a-constant-kept-in-a-register-across-two-tests.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0427-an-implicit-destructor-jumps-with-no-vtable-store.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0427-bit-fields-of-char-are-signed-and-show-in-how-they-are-read.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0427-pool-getslot-with-base-and-index-swapped.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0432-a-plugin-offset-added-once-needs-it-external.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0433-a-pointer-defined-after-its-index-is-the-base.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0433-the-protected-code-was-rewritten-and-it-shows.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0434-went-to-a-label-clears-after-the-callee-is-built.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0435-a-case-that-repeats-the-default-keeps-its-table-entry.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0435-a-const-int-compared-with-a-short-is-a-16-bit-compare.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0435-a-one-case-switch-is-dec-and-jne.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0435-a-running-min-from-a-preset-value-stores-it-first.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0435-a-vector-copied-through-one-slot-is-an-assignment.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0437-a-float-local-stops-constants-folding.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0437-the-order-of-an-or-keeps-a-float-on-the-stack.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0444-a-constant-at-a-second-address-fails-other-functions.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0445-an-unlinked-function-can-decide-an-inlining.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0446-a-byte-loaded-ahead-of-a-branch-from-two-terms.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0446-mov-dec-jne-is-a-one-case-switch.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0451-a-constant-moves-to-the-end-of-a-product.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0451-a-drafts-static-local-needs-an-alias.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0451-an-if-return-inline-stores-each-arm.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0451-zeroing-a-vectors-components-leaves-no-temporary.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0455-a-float-in-rdata-that-isnt-a-constant.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0459-a-failure-flag-set-by-its-own-if-lays-the-failure-first.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0459-a-loops-break-arm-as-else-falls-into-the-code-after.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0459-swapped-global-labels-pass-the-name-check.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0459-two-ifs-where-android-nests-moved-a-far-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0500-a-magnitude-the-original-computes-twice.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0500-a-second-dot-product-summed-y-first.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0500-case-blocks-and-loops-that-return-from-inside.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0501-a-physical-with-no-constructor-inlines-the-entry-list.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0501-model-index-labels-with-the-binarys-names.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0502-a-new-vector-member-moves-a-header-sensitive-function.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0503-a-clamp-that-compares-with-255-twice.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0503-cl-gives-a-file-static-its-own-calling-convention.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0510-a-global-address-and-a-constant-share-a-64-slot-order.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0510-memset-zero-comes-after-the-comparison.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0512-a-bool-assigned-only-constants-is-threaded-away.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0512-a-shifted-size-folds-its-constant.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-0512-fsub-of-two-constants-is-a-const-float.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0512-renderwares-compiler-converts-to-int-in-line.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0513-a-byte-loop-counter-gives-a-countdown.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-0513-a-divide-then-multiply-split-over-two-statements.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0513-a-pad-inline-that-tests-after-getpad.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0513-an-extra-default-case-grows-the-frame.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0513-shared-case-blocks-show-the-case-order.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0513-two-if-chains-threaded-into-one.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0519-a-clean-draft-can-need-another-drafts-code.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0520-a-macro-missing-from-the-sdk-headers-compiles-to-a-call.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0520-a-test-with-no-jump-is-two-equal-arms.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0520-eh-states-count-inlined-news.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0520-jump-sense-of-a-float-compare.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0520-renderwares-compiler-threads-a-flag-set-in-branches.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0520-the-pc-sdks-rphanim-isnt-androids.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0527-a-dot-product-of-itself-from-a-v3d-goes-z-first.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0527-a-postdecrement-loop-indexes-with-minus-one.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-0530-a-call-to-a-function-another-file-inlines.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0536-a-char-array-cleared-as-one-byte-and-the-rest.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0536-a-field-cl-reloads-in-a-loop.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-0536-not-and-test-is-a-complement-and.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0536-p2altmdl-is-five-renderware-objects.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0536-pcs-renderware-checks-an-index-it-loops-over.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0536-pcs-renderware-returns-null-once.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0536-renderwares-compiler-inlines-a-callback-passed-to-an-inlined-function.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0536-renderwares-compiler-orders-error-blocks-backwards.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0538-two-constant-multiplies-stay-apart-with-the-first-on-the-left.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0546-weapon-flags-read-through-a-bool-inline.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0547-a-callers-registers-can-need-a-drafts-body.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0547-a-second-label-for-a-call-to-max-0.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0547-parentheses-keep-a-half-length-common.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0547-reading-a-global-in-both-arms-puts-the-else-last.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0548-a-counter-reset-in-every-branch-is-zeroed-once.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0548-a-local-const-android-inlined-is-a-global-here.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0548-increment-order-in-a-copy-loop.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-0550-a-float-constant-folds-through-an-inline-unless-it-goes-through-a-local.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0550-an-inline-flag-test-keeps-the-shift.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0555-a-callees-definition-changes-its-callers.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0555-a-flag-joining-two-paths-lowers-a-calls-weight.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0555-a-string-global-from-another-file-fails-the-name-check.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0555-dinput-is-in-the-platform-sdks-prerelease-folder.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0555-enumerators-in-a-common-header-move-a-global.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0557-a-local-vectors-fields-are-reused-as-its-results.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0608-population-distances-differ-from-android.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0609-an-unaliased-c-global-overlaps-text-ha.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0609-pcs-rpmatfx-isnt-androids.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0613-a-bit-and-a-bool-compared-with-xor.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0614-a-compare-ahead-of-a-sum-is-a-hoisted-common-arm.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-0621-a-result-read-back-from-the-stack.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0621-acos-times-a-float-constant.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0621-movzx-on-chars-and-j.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0622-i-plus-one-lets-cl-step-a-pointer.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-0622-pcs-tristripper-isnt-androids.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0622-renderwares-compiler-tests-a-loops-first-iteration-again.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0622-the-chunk-under-bamesh-is-three-sdk-objects.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0624-an-uninitialised-return-local-lives-in-an-argument-slot.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0638-a-wrong-label-can-get-a-second-one.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0639-a-test-the-inlined-flush-jumps-past.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0641-two-bit-tests-of-one-word-load-it-once.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0645-cl-keeps-a-value-in-edx-across-a-call-into-its-own-file.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0645-inline-asm-gets-a-frame-only-with-labels.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0645-self-tail-recursion-becomes-a-loop.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0645-testing-bit-31-is-a-shift.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0649-a-comparison-with-the-constant-loaded-first-is-max-with-it-first.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0650-fcom-fzero-then-fchs-is-the-abs-macro.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0651-a-zero-stays-in-a-register-only-as-far-as-the-original-uses-it.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0654-model-flags-16-bit-tests.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0655-object-type-tests-are-if-chains.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0656-a-clamp-spilled-to-the-stack-is-cmaths-not-the-macro.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0656-a-compound-multiply-reorders-where-the-written-out-product-doesnt.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0656-simple-transform-zeroes-itself.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0700-zero-fills-of-a-member-as-rep-stosd-is-a-memset-constructor.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0701-an-unreferenced-register-call-is-a-static-that-inlined.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0701-chained-assignment-stores-right-to-left.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-0702-identical-adjacent-cases-stay-separate.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0702-return-true-after-each-test-lays-it-before-the-body.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0702-sete-al-then-test-al-is-a-bool-set-by-the-first-test.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0710-setne-without-xor-needs-bool8.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0711-jump-table-with-equal-entries.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0715-a-switch-whose-misses-share-one-exit.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0716-short-loop-padding-in-script4.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0830-if-return-true-return-false-has-no-xor.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0421-including-new-gets-operator-new-array.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0623-a-switchs-case-groups-from-its-index-table.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0623-locals-set-before-an-early-return.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0735-a-conditional-expression-spills-what-an-if-keeps-in-a-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0735-a-temporary-copied-into-a-cvector-needs-an-assignment.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0735-an-anonymous-enum-with-a-name-after-it-is-a-member.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0735-one-new-per-branch-keeps-its-own-unwind-state.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-0737-a-file-static-store-can-sink-past-other-memory.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0738-a-jump-back-to-a-flags-initialisation-is-a-store-of-the-same-value.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0738-an-inclusive-upper-bound-is-jg-not-jge.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0742-a-static-arrays-data-check-takes-the-padding-after-it.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0742-cgeneral-int-random-in-range-adds-to-min.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0742-crgbas-constructor-is-a-call-but-postfx-builds-colours-in-place.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0742-zero-minus-keeps-a-negation-that-folds-into-a-constant.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0755-a-draft-can-take-an-accepted-inline-copy-with-it.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0756-a-draft-a-matching-function-needs-stays-out-of-nonmatching.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0756-a-file-static-global-lets-a-load-cross-its-store.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-0756-a-float-constant-of-minus-two-is-an-integer-random-range.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0756-an-eight-byte-char-array-aligns-the-frame.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0756-cl-factors-a-constant-out-of-x-times-c-plus-c.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0756-cstreaming-tests-the-loop-counter-for-a-txd-in-a-channel.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-0756-strcmp-with-a-literal-is-repe-cmpsb-of-its-length.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0759-an-inline-in-a-cycle-is-only-inlined-once-compiled.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0807-a-counter-set-before-a-minus-one-index.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-0807-a-null-result-declared-first-takes-edx.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0811-specialfx-inline-copies-sit-under-skidmarks.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0811-static-local-guard-names-renumber.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0818-a-bit-tested-twice-stays-in-a-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0818-a-loop-clearing-two-members-keeps-zero-in-a-register.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-0818-a-wrong-label-needs-a-second-label.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0818-an-if-around-a-switch-puts-the-false-return-last.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0823-a-negated-cosine-added.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0823-normalise-tests-the-zero-case-first.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0824-a-draft-callee-can-stay-outside-nonmatching.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0824-an-aligned-local-array-gives-an-aligned-ebp-frame.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0824-android-assignment-operators-can-keep-floats-on-the-x87-stack.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0838-a-constant-a-draft-folded-isnt-in-the-binary.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0838-find-who-called-a-fault-under-wine.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0846-a-class-accepts-in-passes.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0846-a-draft-wrapped-away-can-break-an-inline.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0849-one-case-switch-gives-dec-jne.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0849-seconds-times-1000-folds-only-one-way-round.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0849-vtable-entries-need-the-virtuals-name.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0854-a-word-read-of-a-two-byte-class.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-0854-two-ifs-push-later-than-one.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0856-a-skip-loop-collapses-only-on-a-plain-increment.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-0856-testing-a-short-top-bit-is-test-dh-dh.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0905-a-test-after-an-inlined-switch-gets-threaded-past.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0905-try-func-passes-delete-where-the-original-has-delete-array.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0906-an-undefined-label-plus-offset-is-a-wrong-array-index.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-0945-two-strcpys-of-one-character-become-a-word-store.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-0946-minus-equals-elapsed-milliseconds-multiplies-by-minus-1000.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-0947-a-static-set-from-a-call-read-through-a-local.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-0954-a-switch-whose-default-walks-the-list.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-0954-float-sums-are-reordered-whatever-the-source-order.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1001-a-template-whose-only-user-is-in-asm.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-1001-masking-a-byte-with-not-0x80.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1001-seek-entity-template-inlines-more-than-cl.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-1004-a-shared-return-and-shrink-wrapped-push-from-a-bool-result.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1004-an-inline-called-in-a-loop-stays-inlined.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-1007-a-bool-array-set-in-a-loop-is-a-dword-store.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-1007-a-constant-before-the-screen-scale-isnt-folded.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1007-byte-loop-counters-give-down-counted-loops.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-1007-the-label-named-ms-slots-is-one-word-early.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-1035-file-parsers-compare-chars-unsigned.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-1036-an-inline-accessors-copy-can-be-accepted.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-1036-testing-the-entry-in-place-moves-the-loop-pointer.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-1036-zero-inits-at-the-declaration-move-above-an-inlined-loop.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-1042-min-max-written-as-if-else-reuses-the-argument-slots.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-1043-a-signed-byte-count-tested-before-its-float-copy.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1051-a-field-tested-twice-is-two-terms.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1051-chained-assignments-store-right-to-left.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-1051-implicit-members-of-a-class-another-file-news.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-1054-a-one-bit-alpha-store-is-branchless.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1054-a-static-draft-may-only-differ-by-its-convention.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-1054-cl-reassociates-a-chain-of-ors.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-1054-d3d9-headers-by-relative-path.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-1054-rwcores-d3d9-driver-objects-in-the-game.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-1057-a-register-compare-encoded-the-other-way.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-1111-a-macro-clamp-of-an-inlined-clamp-tests-twice.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-1111-fsub-of-a-negative-constant-is-minus-minus.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1117-2d-and-3d-magnitude-inlined-together.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1117-nop-before-a-short-word-compare.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-1121-a-commutative-load-order-from-one-pointer-wont-move.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1121-pc-collision-tests-differ-from-androids.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-1212-a-float-and-returned-as-a-bool.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1212-a-store-both-arms-share-kept-twice.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1212-early-returns-leave-a-jump-to-the-next-instruction.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1227-a-compare-added-to-a-count-isnt-an-increment.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1227-pc-road-block-peds-appear-nearer.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-1233-a-random-range-with-constant-bounds-folds-to-a-negated-span.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1233-seek-radii-at-86fc28-are-not-the-standard-seeks.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-1242-a-float-passed-on-through-a-named-local.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-1242-a-switch-case-that-only-sets-null.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1242-a-whole-eax-bool-return-is-an-and-expression.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1242-pc-die-tasks-differ-from-android.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-1251-an-early-return-keeps-the-result-in-its-register.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1251-cpointroute-has-a-destructor.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-1251-the-float-compared-first-is-loaded-first.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1253-rwd3d9setrenderstate-is-inlined-up-to-a-budget.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-1253-the-9044-compiler-treats-file-statics-like-externs.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-1310-switch-from-an-inlined-bool-helper.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1311-bracketed-product-keeps-two-constants.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1313-a-static-const-float-stays-a-float-in-pow.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1313-calls-in-a-sum-follow-declaration-order.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-1313-entryinfonode-add-clears-previous.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-1317-a-while-loop-before-a-call-keeps-it-a-call.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-1317-assigning-erases-result-reorders-its-argument.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-1317-std-vector-code-comes-from-the-toolchains-header.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-1318-a-constant-ternary-for-a-subtask-is-two-calls.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1318-a-createsubtask-switch-with-no-initial-null.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1318-a-negated-dot-product-that-is-a-multiply.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1318-a-vector-built-from-three-expressions.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-1318-gotopointandstandstill-settarget-compares-the-radius-with-itself.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-1338-compare-constant-off-by-one.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1338-dropped-getter-call.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-1451-a-bool-set-in-switch-cases-is-threaded-only-without-a-join.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1451-a-case-returning-null-sets-the-pivot-without-a-compare.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1451-a-cases-place-decides-which-tail-it-merges-into.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1455-a-clamp-that-tests-the-bound-first.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1455-pc-complex-die-differs-from-android.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-1501-a-self-tail-call-becomes-a-loop.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-1501-an-early-return-folded-into-the-else.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1501-two-factors-of-a-product-in-two-statements.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1501-where-a-copy-goes-moves-every-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-1509-a-pointer-tested-as-bool-with-a-ternary.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1509-inline-dotproduct-sums-differently-from-the-written-sum.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1513-inline-getter-changes-registers.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-1513-negated-bool-call-byte-sbb.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-1513-switch-default-reads-argument-slot.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1540-tweak-floats-are-read-from-their-own-rdata.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-1543-7faa00-is-the-sdks-32-bit-index-buffer-create.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-1543-a-result-variable-keeps-false-in-a-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-1543-cl-makes-an-and-with-ffff7fff-a-byte-and.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-1543-the-9044-compiler-compares-memory-with-a-dword-loop.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-1543-the-9044-compiler-folds-a-constant-local-tables-entry.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-1610-a-half-cosine-plus-a-half-is-factored.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1610-a-ternary-between-two-members-is-an-integer-copy.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1610-a-uint8-sum-before-a-modulo.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-1610-an-early-return-pushes-a-register-later.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-1610-eh-states-follow-the-cases-source-order.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-1610-if-ge-zero-else-for-a-float-test.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1611-a-ctor-label-naming-another-class.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-1611-pc-subtask-chains-end-in-task-finished.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-1615-a-constant-in-a-register-shows-two-comparisons-share-it.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-07-1615-a-float-local-loaded-then-replaced.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1615-a-switch-compare-tree-split-shows-a-hidden-case.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1615-return-true-after-the-epilogue.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1705-an-inline-added-to-a-shared-header-moves-another-files-code.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-1705-androids-plist-null-isnt-in-the-original.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-1705-static-guard-names-change-in-the-nonmatching-build.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-1733-a-float-copy-through-a-nested-assignment-uses-the-fpu.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1733-an-out-of-line-cvector-product-shows-its-operand-order.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-1733-one-or-among-early-returns-moves-their-shared-block.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1804-a-negation-by-minus-one.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1804-a-parity-jump-is-a-less-or-equal.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1804-a-zero-reloaded-into-the-result-register.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1804-case-order-rotates-scratch-registers.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-1804-identical-case-bodies-keep-their-own-epilogues.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1814-and-or-without-parentheses.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1814-clamp-a-local-not-an-inline-call.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1814-early-returns-keep-minus-one-in-a-register.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1814-parenthesise-a-product-to-keep-its-factors.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1819-a-callees-body-lets-a-ref-local-share-an-argument-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-1819-dead-copies-the-original-keeps.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-1824-a-class-result-built-on-each-path.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-1824-a-loop-counter-zeroed-before-a-call.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-1824-a-moved-function-can-turn-a-register-compare-round.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-1824-a-test-of-a-bitfield-count-ahead-of-its-loop.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-1833-a-single-use-float-local-is-computed-at-its-use.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-1833-createsubtask-inlined-at-constant-call-sites.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-1833-max-operand-order-in-fcomp.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1839-a-precomputed-square-is-added-first.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-1839-a-timer-tested-twice.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1844-a-drafts-static-renumbers-the-files-other-statics.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-1844-a-visible-callee-lets-a-load-survive-the-call.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-1844-three-bools-in-adjacent-bytes-are-an-array.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-1854-task-timer-stop-keeps-dur-minus-elapsed.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-1936-equality-with-a-call-keeps-its-operand-order.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-1936-switch-default-shares-the-final-return.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1945-a-two-case-switch-with-a-shared-body-is-an-if-chain.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-1945-cplaceable-getright-inlines-as-an-if-return.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-2035-one-case-returning-keeps-the-others-in-a-register.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-2035-the-compared-constant-passed-on.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-2056-a-for-loops-first-test-is-je-in-the-9044-compiler.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-2056-rpworlds-d3d9-objects-in-the-game.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-2056-the-9044-compiler-zero-extends-a-ushort-inside-the-loop.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-2121-a-throttle-cleared-and-added-to-in-each-arm.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-2121-a-vector-sum-works-out-its-right-operand-first.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-2121-pc-plane-and-heli-ai-differ-from-android.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-07-2139-an-inline-copy-that-calls-a-constructor-the-file-defines.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-2139-patrol-route-labels-that-name-the-wrong-function.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-2139-scanner-loop-index-incremented-after-the-load.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-2147-a-null-store-before-the-if-gives-the-case-its-own-zero.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-2147-shared-case-labels-for-one-merged-block.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-2152-a-bool-from-a-flag-test-ends-and-al-1.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-2152-a-dead-test-leaves-its-load.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-2152-switch-case-blocks-follow-the-source-with-shared-bodies-grouped.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-2156-plane-tests-add-a-negated-distance.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-2157-a-repeated-test-through-another-address-is-an-inlines-own.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-2158-a-duplicated-tail-with-its-own-epilogue.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-2230-a-dead-block-still-numbers-its-exception-states.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-07-2230-a-jump-table-from-zero-needs-a-case-zero.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-2230-an-explicit-instantiation-changes-inlining-elsewhere.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-2230-two-early-returns-share-their-pushed-arguments.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-2239-a-constructor-defined-later-still-inlines.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-2239-two-calls-not-a-ternary-argument.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-2253-global-delete-aliased-to-a-class-delete.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-07-2254-bracketed-product-keeps-its-factor-order.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-2255-weapon-audio-entity-constructor-order.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-2258-a-nested-accessor-called-in-a-loop-is-called-once-before-it.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-07-2319-a-post-decrement-count-keeps-cl-from-unrolling.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-07-2319-an-aligned-global-gives-an-ebp-frame.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-07-2319-cl-folds-a-one-bit-mask-compare-into-test.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-07-2342-a-divide-then-multiply-by-constants-folds.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-07-2342-a-member-as-the-temporary-of-a-conversion.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-2342-chained-assignment-stores-the-right-hand-member-first.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-07-2342-cover-coordinates-result-is-ignored.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-08-0008-a-bool8-return-gives-a-bare-setcc.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-0008-a-switch-of-returns-keeps-merged-blocks-in-another-order.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-0044-pc-ik-task-clones-pass-an-empty-id.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-08-0107-a-clearing-loop-before-a-call-lets-it-inline.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-0107-android-temporaries-for-array-indexes-swap-registers.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-0129-a-case-that-does-what-the-default-does.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-0129-a-draft-left-compiled-for-its-callees-copy.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-08-0129-a-template-instances-statics-where-android-has-literals.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-08-0129-inline-members-defined-in-the-file-whose-copies-they-are.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-08-0130-a-base-class-alias-of-a-pointer-costs-a-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-0130-an-empty-user-declared-destructor-stores-the-vtable-again.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-08-0130-eh-states-stop-at-the-last-call-that-can-throw.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-08-0138-a-callees-body-lets-temporaries-share-a-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-0138-a-guard-bit-with-no-code-is-an-empty-constructor.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-08-0138-x87-operand-order-follows-whether-a-callees-body-is-compiled.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-0146-cl-factors-a-float-sum-unless-a-product-is-parenthesised.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-0146-parentheses-round-a-product-move-the-x87-scheduling.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-0200-a-memcpy-into-a-local-array-aligns-the-renderware-frame.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-0200-a-two-value-flags-test-is-a-switch-where-it-is-dec-and-sub.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-0203-a-bool-returned-once-stays-in-a-register.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-0203-integer-compare-operand-order.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-08-0210-a-bitfield-getter-reloads-the-flags.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-0210-accept-drops-the-underscore-of-a-label.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-08-0210-an-unused-local-keeps-a-value-on-the-fpu-stack.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-0309-a-local-declared-inside-a-nested-if-loads-late.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-08-0309-a-null-test-in-the-assignment-condition-loads-into-a-temporary.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-0309-a-ternary-between-consecutive-enum-values-on-a-bit-field-is-an-or.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-08-0309-returning-the-constant-keeps-the-local-out-of-the-return-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-0317-a-clamp-that-tests-its-upper-bound-twice-is-max-of-min.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-0317-a-copy-of-a-member-just-stored-reloads-when-another-store-comes-between.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-08-0317-a-placeables-matrix-copied-through-the-const-getter.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-0317-a-raw-byte-takes-a-bit-with-and-not-and-or.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-08-0317-cl-inlines-a-later-defined-function-too.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-0317-one-statement-per-case-gives-one-jump-table.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-0317-swapped-base-and-index-can-be-declaration-order.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-0323-a-float-zero-read-through-an-int-pointer-stays-on-the-stack.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-0323-copying-a-cvectors-bits-leaves-its-last-member-in-a-register.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-0323-script-compares-go-straight-to-updatecompareflag.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-0329-a-bool-accessor-reads-its-bit-with-shr.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-0329-a-bool-set-in-an-if-isnt-a-sete.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-0329-a-dead-store-stays-while-its-locals-scope-runs-past-a-call.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-0329-an-inlines-result-in-a-local-keeps-it-out-of-line.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-0408-a-draft-can-change-functions-that-dont-call-it.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-08-0408-a-loop-counter-incremented-first-keeps-a-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-0408-a-negated-or-returned-at-the-end-is-an-early-return.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-0408-a-new-value-for-an-argument-takes-its-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-0408-pc-adds-a-float-to-a-byte-speed.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-08-0434-an-inlined-memcpy-into-a-big-local-array-aligns-the-frame.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-0434-cl-drops-a-call-whose-result-it-throws-away.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-0730-enumerators-in-a-shared-header-swap-playloadeddialogue.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-0824-cplaceable-getright-inlined-where-this-build-calls-it.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-0851-a-float-scaled-in-an-if-stays-on-the-x87-stack.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1046-a-functions-statics-are-in-reverse-order.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-08-1046-an-unused-float-to-byte-conversion-keeps-its-ftol.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1046-one-block-with-two-entries-was-written-twice.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1121-an-isset-test-before-a-called-isoutoftime.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-1121-fromsubtract-subtracts-x-first.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1121-two-returns-of-one-call-set-ecx-before-the-push.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-08-1159-callee-body-in-place-with-its-calls-out-of-line.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-1159-colour-global-as-static-data.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-08-1159-index-list-in-two-threes.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-08-1213-inline-copies-at-a-files-start-match-from-its-uses.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-1213-steering-clamps-and-min-with-the-constant-first.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1213-the-x-term-of-a-squared-distance-loads-its-factors-swapped.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-08-1220-a-return-test-then-an-if-else-puts-one-case-out-of-line.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1220-an-if-block-lets-an-address-taken-local-share-a-spill-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-1220-pc-train-code-differs-from-android.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-08-1221-a-function-compiled-without-optimisation.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-08-1226-a-bool-set-by-an-if-stays-in-a-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-1226-a-byte-tested-above-zero-with-jbe.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1226-a-one-bit-flag-returned-with-and-al.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-1237-a-divide-by-a-constant-is-a-file-local-reciprocal.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1237-a-float-loaded-before-a-position-select.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-08-1237-a-null-anim-test-stores-the-zero-register.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1254-a-default-in-the-else-shares-the-ret.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1254-a-retry-loop-with-the-count-tested-first.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-08-1254-an-inline-if-chain-keeps-its-pointer.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-1318-eventhandler-duck-lengths.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-08-1318-return-not-break-shares-a-null-path.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1318-three-way-getter-double-null-test.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1339-a-protection-jump-doesnt-mean-the-bytes-moved.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-08-1339-a-sector-clamp-that-calls-floor-twice.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-1339-double-floor-pops-after-add-esp.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1339-isvalidslot-and-gettxd-test-the-slot-pointer.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1339-true-false-returns-fill-eax.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1358-a-crect-temporary-is-eight-bytes-of-frame.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-1358-round-robin-registers-shift-after-a-differing-case.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-1358-weapon-flag-test-through-isweaponflagset.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1358-x-times-minus-one.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1413-a-redundant-parenthesis-moves-a-reload-in-an-unrolled-loop.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-08-1413-a-scale-by-a-global-loaded-once.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1413-inline-copies-before-pedgeometryanalyser.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-08-1413-min-with-the-constant-first.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1413-recompute-the-expression-to-keep-the-local-on-the-fpu-stack.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1413-two-getpositions-under-one-test-as-constructor-arguments.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-08-1423-an-inline-callees-body-lets-a-global-stay-in-a-register.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-1444-a-uint8-getter-keeps-the-byte-load-apart.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-1444-one-cross-jump-and-fp-operand-order-in-cgarage-update.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1445-a-cast-in-each-use-keeps-a-byte-in-ebx.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-1445-a-constant-one-ulp-under-a-round-value-is-a-product.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-08-1445-clearmousehistory-is-a-member-on-pc.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-08-1445-parentheses-keep-a-float-constant-chain-apart.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1520-a-call-argument-evaluated-into-a-local-first.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-08-1520-a-float-cast-moves-the-argument-store-before-this.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1520-a-script-flag-cleared-before-the-call.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1520-a-separate-swap-temporary-gets-its-own-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-1534-a-static-global-flips-an-unrelated-product.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1534-ccolpoint-has-an-empty-constructor.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-08-1534-parenthesise-a-compound-assignments-quotient.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1553-a-loop-exit-test-moved-into-the-loop.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-08-1553-parentheses-keep-a-negated-product-whole.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1559-a-negated-angle-constant-keeps-its-fchs-outside.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1559-pc-plane-code-differs-from-android.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-08-1600-a-compare-flag-set-in-an-if-keeps-its-frame-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-1600-fchs-in-a-determinant-means-negated-slopes.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1642-cl-also-keeps-locals-in-dead-argument-slots.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-1642-cl-reorders-a-float-sum-whatever-the-source-order.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1642-rpskins-x86-blend-is-one-function-split-in-four-rows.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-08-1700-values-computed-before-a-store-stay-in-memory.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-08-1702-commutative-float-operands-are-ordered-by-cl.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1702-inlined-clamp-stores-constants-directly.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1702-strcpy-of-one-character-is-a-word-store.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-08-1734-a-bool-getter-tests-with-shr.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-08-1734-constant-returns-share-the-epilogues.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1734-declaration-order-decides-which-local-is-spilled.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-1734-inline-weight-of-a-call-site.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-1734-physical-getmatrix-has-no-allocation-check.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-08-1745-a-constant-at-a-join-is-an-assignment-in-that-branch.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-1745-a-negated-x87-compare-is-an-or-with-the-branches-swapped.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1745-a-ternary-setcc-follows-the-written-condition.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1745-case-order-decides-which-switch-tails-merge.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1745-pc-map-functions-take-fewer-arguments.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-08-1831-a-copy-passed-as-a-temporary-frees-its-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-1831-a-same-file-callee-that-only-reads-keeps-a-pointer-live.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-1831-sine-and-cosine-worked-out-once-for-two-vectors.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1845-a-bit-field-set-before-a-status-store-takes-another-register.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-08-1845-a-counting-while-loop-compiles-to-a-division.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-08-1845-an-if-else-assignment-keeps-the-initial-null-on-the-stack.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-1845-floor-is-cmaths-floors-copy.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-1900-a-flag-store-next-to-a-shared-tail-decides-cross-jumping.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1900-an-fdiv-by-a-pooled-constant-is-a-static-const-divisor.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1900-inline-virtuals-in-a-task-header-moved-another-files-schedule.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-08-1940-a-declaration-in-vehicle-h-moves-eventhandler.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-1940-findtyrenearestpoint-returns-a-piece-type-minus-13.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-08-1940-not-less-than-is-not-greater-or-equal.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1940-switch-cases-in-the-order-of-their-constants.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1950-an-inlined-copy-squares-y-first.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1951-a-repeated-expression-keeps-a-value-on-the-x87-stack.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1951-an-index-local-gives-sub-and-add-around-the-address.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-1951-two-float-constant-multiplies-folded-on-a-call-result.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1955-a-flag-pushed-from-ecx-without-a-load.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-08-1955-a-loop-bound-compared-with-jle.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-08-1955-androids-unused-local-is-a-hint.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-08-1955-float-compares-through-the-flag-fix-earlier-tails.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1955-which-locals-order-a-commutative-fadd.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1959-a-float-copied-out-as-an-int-stays-in-memory.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-1959-set-then-override-keeps-the-branch.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-1959-tail-duplication-moves-with-unrelated-cases.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-2003-a-constant-first-strcmp-keeps-its-int.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-2003-dotproduct-operands-and-a-written-out-magnitude.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-2003-scanforblockednodes-passes-the-local-dir.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-08-2024-a-folded-test-weighs-on-a-blocks-inlining.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-2024-a-for-loops-counter-outlives-the-loop.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-08-2024-an-inlines-product-is-reassociated.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-2024-float-equals-a-literal-is-an-integer-compare.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-2024-scale-two-blends-after-their-if-chain.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-2027-rect-temporaries-in-sibling-calls-each-get-a-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-2027-swapped-twin-functions-break-the-build.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-08-2032-task-createsubtask-finished-case.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-2046-a-drafts-static-locals-have-other-names-in-the-nonmatching-build.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-08-2046-a-file-local-inline-gives-the-files-out-of-line-copy.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-2046-a-switch-on-the-index-plus-what-was-taken-off.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-2046-constant-multiplies-in-one-expression-fold-into-one.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-2142-a-late-initialised-local-is-declared-where-it-is-set.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-2142-an-inline-getter-moves-scheduling-and-registers.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-2142-early-returns-that-read-the-result-local-are-one-return.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-2142-fragile-collide-response-flips-with-any-shared-declaration.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-08-2142-gravity-is-a-literal-the-asm-labels-gravity.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-08-2142-three-case-values-as-range-compares.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-2143-a-static-const-in-an-unrolled-loop-is-loaded-from-rdata.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-08-2143-a-zeroing-else-without-its-return-moves-the-arm-after-the-return.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-2143-an-if-assigned-parameter-keeps-an-inline-select-on-the-x87-stack.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-08-2143-unused-locals-beyond-a-count-not-modulo-eight.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-2213-a-reference-local-before-a-call-costs-the-zero-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-2217-byte-stores-in-reverse-field-order-are-a-chained-assignment.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-08-2217-cl-unrolls-a-short-float-loop-with-a-variable-count.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-08-2224-a-bitfield-read-as-less-than-one.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-2224-a-literal-aliased-in-one-unit-breaks-other-units-drafts.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-08-2224-a-switchs-first-block-goes-last.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-2224-an-int-ternary-sets-all-of-eax.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-2224-plus-equals-and-a-written-out-sum-load-in-other-orders.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-2244-a-flag-cleared-after-the-call.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-08-2244-a-local-shared-by-two-cases-moves-the-whole-frame.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-08-2244-an-if-around-the-store-shares-the-case-return.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-2244-patrol-route-add-keeps-the-false-return-last.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-2252-modff-and-powf-are-math-h-inlines-over-doubles.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-08-2325-a-matrix-inverted-into-itself-is-copy-initialised.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-08-2325-a-patched-first-instruction-can-still-match.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-08-2325-a-return-false-laid-out-right-after-its-test-is-an-else.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-08-2325-inline-getters-brought-the-collide-response-back.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-09-0039-a-bool-local-puts-the-or-body-first.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-0039-a-global-object-before-function-statics-renumbers-their-guards.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-09-0039-a-product-chain-is-reordered-unless-its-factors-are-locals.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-0039-a-vector-built-by-its-constructor-stays-on-the-fpu-stack.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-0039-an-unused-float-compare-is-two-arms-storing-the-same-value.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-0039-cmp-1-sbb-neg-is-less-than-one.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-09-0039-crects-constructor-takes-bottom-before-top.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-09-0039-gettimestepinseconds-divided-by-a-member-is-reassociated.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-0146-bool-set-before-a-compare-chain.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-0146-dot-product-term-order-is-not-the-sources.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-0146-product-in-each-arm.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-0202-guard-words-renumber-with-initialisers.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-09-0202-header-constants-two-headers.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-09-0233-a-call-whose-result-is-dropped-is-an-empty-if.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-09-0233-pc-fireinstanthit-differs-from-android.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-09-0244-a-files-header-constants-start-its-rdata.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-09-0302-data-check-reads-padding-after-a-constant.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-09-0313-a-clamp-that-copies-the-limit-is-an-if-per-arm.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-0313-an-unused-load-of-a-bool-is-an-if-with-identical-arms.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-0313-fabs-of-a-double-constant-compared-as-a-float.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-0320-initialisers-drop-zero-stores.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-09-0320-named-atexit-labels.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-09-0326-atexit-only-initialisers-have-no-key.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-09-0326-const-class-static-copied-from-another.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-09-0326-made-up-thunk-labels-fail-the-name-check.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-09-0449-a-header-block-is-inside-its-files-bss.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-09-0449-link-order-within-a-folder-is-ascii.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-09-0502-a-files-data-table-strings-come-before-its-header-constants.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-09-0512-adding-a-multiple-of-itself-is-folded-unless-parenthesised.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-0550-an-accepted-call-to-max-links-elsewhere.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-09-0606-a-bool-inline-returns-the-mask-without-a-compare.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-0606-a-case-assigning-the-default-keeps-its-own-block.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-0606-a-conditional-expression-moves-a-functions-registers.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-0606-assign-after-the-early-return-test.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-09-0633-a-same-file-callee-keeps-an-x87-value-across-the-call.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-09-0633-switch-case-order-decides-which-calls-share-code.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-0645-a-dead-store-keeps-a-case-zero-test.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-0645-a-literal-argument-decides-an-inline.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-09-0645-one-return-of-the-variable-instead-of-early-returns.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-0651-a-second-alias-label-makes-a-name-contested.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-09-0651-an-early-return-keeps-a-later-call-out-of-line.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-09-0651-callees-defined-in-the-file-let-addresses-stay-unescaped.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-09-0655-a-2d-distance-kept-on-the-fpu-is-two-float-locals.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-0655-a-pointer-reloaded-from-a-parameter-on-one-path-is-an-uninitialised-local.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-0655-a-results-array-larger-than-its-max-count.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-0655-a-switch-whose-tail-loads-the-variable-wants-assignments.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-0704-anim-group-enumerators-flip-the-collide-response.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-09-0704-chained-assignment-stores-right-to-left.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-09-0704-early-returns-in-sequence-or-one-test.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-0704-for-loop-skipping-comment-lines-calls-twice.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-09-0704-group-responses-return-the-callees-allocator.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-09-0710-a-const-local-copy-of-a-global-keeps-it-in-a-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-0710-an-eight-byte-struct-local-aligns-the-frame.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-0710-locals-scoped-to-their-blocks-shrink-the-frame.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-0710-renderware-built-with-the-games-compiler.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-09-0727-a-call-result-in-a-local-keeps-the-arms-pushes-apart.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-0727-a-piece-type-switch-is-an-if-chain.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-0727-an-if-else-around-the-work-saves-a-register-late.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-0727-an-inline-callees-body-lets-a-value-live-across-the-call.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-09-0751-a-2d-magnitude-from-a-copy-initialised-cvector2d.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-0751-a-null-store-after-delete-not-skipped.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-0751-an-else-arms-call-inlined-at-weighted-72.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-09-0751-enumerators-added-to-a-shared-header-can-flip-another-units-frame.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-09-0753-a-min-of-a-magnitude-with-the-constant-first.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-09-0753-the-time-step-in-the-call-schedules-a-negation-early.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-0841-a-local-declared-at-its-use-drops-a-store-and-a-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-0841-a-model-test-or-a-cheat-and-wheel-tests-without-parentheses.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-0841-a-multiply-in-each-arm-of-an-if-else.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-0841-abs-of-an-abs-is-an-out-of-line-call.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-09-0841-cmp-plus-one-jae-is-less-than-a-constant-plus-one.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-0841-flags-added-not-ored.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-09-0841-not-greater-is-je-less-or-equal-is-jp.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-0841-the-data-check-says-which-sites-use-the-literal.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-09-0841-the-matrix-pointer-flips-a-dot-products-operand.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-0841-zeros-assigned-in-each-case-move-cvector-temporaries.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-0949-a-statement-copied-into-both-branches-merges-with-other-registers.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-1012-assignment-order-in-a-loops-first-if-aligns-its-head.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-09-1023-stores-in-every-arm-are-hoisted-above-the-test.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-1309-an-unrelated-float-argument-moves-an-faddp.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-1327-getforward-hoists-both-getmatrix-calls.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-09-1354-a-declared-then-assigned-vector-keeps-its-temporary.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-1440-an-else-chain-merges-returns-forward.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-1451-equivalent-pool-ctor-rewrites-new-alias.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-09-1539-a-big-same-file-function-inlined-with-its-switch-folded.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-09-1540-a-flag-set-by-an-if-not-ored.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-09-1545-a-char-array-initialised-with-one-character.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-1545-a-guarded-tail-after-a-switch-goes-with-its-first-case.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-1546-cdoor-constructor-is-a-memset.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-09-1547-a-getter-on-a-call-result-moves-the-call-first.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-09-1548-a-dot-product-through-the-pointer-parameter.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-1549-a-dead-initialiser-and-a-reset-give-the-registers.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-1550-a-bool-to-a-bitfield-as-if-else.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-1551-max-as-an-if-and-loop-products-that-flip-in-pairs.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-1606-a-bool-from-a-compare-retests-a-condition.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-1614-a-chained-assignment-picks-which-local-stays-in-memory.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-1614-a-constant-between-a-global-and-a-call-loads-the-global-late.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-09-1614-a-sentinel-set-on-each-path-that-needs-it.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-1614-an-inline-the-original-inlines-only-with-a-higher-inlt.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-09-1637-a-three-term-if-raises-a-calls-inline-weight.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-09-1637-a-zero-added-to-z-turns-its-add-round.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-1637-camera-h-declarations-and-4c27d4-by-count.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-09-1637-parentheses-stop-cl-sharing-a-factor-between-two-products.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-1642-a-bool-flag-set-from-a-bool-call-with-setne.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-1642-a-clamp-of-a-byte-that-folds-to-a-reload.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-09-1642-a-draft-kept-compiled-for-its-inline-copies.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-09-1642-a-heading-kept-on-the-x87-stack.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-1642-a-switch-orders-the-funclets.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-09-1644-an-inline-pc-calls-out-of-line-inlined-by-one-caller.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-09-1644-fild-then-fsub-is-a-float-subtraction.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-1644-two-arms-share-a-call-only-when-it-ends-both.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-1657-a-bool-cast-into-a-dword-bit-field-gives-setne-movzx.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-09-1657-a-zero-register-in-a-switch-prologue-is-a-zeroed-local.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-1657-an-add-in-its-own-statement-is-scheduled-later.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-09-1657-an-early-return-in-a-case-keeps-minus-one-in-a-register.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-09-1657-inline-counts-in-shared-headers-flip-three-more-functions.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-09-1657-the-compare-flag-store-pattern-gives-the-source-form.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-1657-the-same-call-twice-in-one-condition.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-1709-a-vector-declared-then-assigned-keeps-its-temporary.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-1710-a-tail-jump-that-keeps-the-callers-argument.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-09-1711-a-store-of-the-default-before-the-test.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-1712-an-inline-inlined-at-one-call-site-only.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-09-1732-a-bool-cast-into-a-bitfield-skips-the-zeroing.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-1732-an-early-return-joins-the-switchs-shared-return.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-1732-sub-je-dec-je-is-a-switch.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-1738-a-switch-without-a-default-reads-the-new-temporary.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-1738-compare-the-short-field-not-its-int-copy.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-1834-a-loop-form-sets-the-inline-weights-after-it.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-09-1837-reread-the-field-instead-of-a-local-copy.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-1903-a-shared-store-last-lets-branches-merge-into-the-else.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-1910-a-branching-ternary-lays-out-its-true-arm-first.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-1914-labels-c-plus-plus-filt-cant-read.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-09-1934-accept-picks-a-second-label-the-nonmatching-link-loses.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-09-1934-pc-ped-to-player-conversations-differs-from-android.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-09-1934-switch-or-if-chain-from-the-compare-order.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-2030-a-table-defined-out-of-order-compares-its-padding.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-09-2048-an-early-return-shares-the-last-copy-when-its-if-wraps-the-rest.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-2112-a-post-increment-in-the-call-keeps-a-pool-slots-null.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-09-2112-one-condition-for-two-cases-that-return-early.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-2130-a-negated-dot-product-against-a-positive-constant.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-09-2130-an-early-return-block-from-a-final-if-return-true.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-2146-members-of-a-class-template-count-unused.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-2150-a-negated-or-puts-return-true-inline.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-2257-pc-transition-finished-has-no-loading-scene-flag.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-09-2257-test-ja-is-an-unsigned-less-or-equal-zero.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-09-2257-this-kept-on-the-stack-from-a-call-on-another-object.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-2347-an-unused-inlines-body-flips-stats-cpp.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-09-2352-a-moved-functions-short-esp-form-is-equivalent.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-10-0033-a-bool-expression-in-an-int8-gives-movsx.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-10-0033-a-vector-divide-written-as-times-one-over.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-10-0033-a-vector2d-divided-through-operator-slash-keeps-a-copy-of-y.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-10-0033-a-wrong-alias-resolves-to-another-function-without-error.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-10-0044-a-first-case-jumping-to-the-end-is-the-else-of-a-negated-if.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-10-0052-a-divisor-named-once-becomes-a-reciprocal.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-10-0140-two-stats-flips-cancel.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-10-0146-a-null-pushed-for-a-ped-argument.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-10-0146-an-accept-repoints-the-files-zero-constant.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-10-0146-two-returns-tail-call-through-the-argument-slot.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-10-0216-array-fill-loop-order.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-10-0252-assigning-a-default-constructed-temporary.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-10-0255-a-case-adding-to-a-fallen-through-value-is-one-constant.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-10-0255-a-member-byte-kept-in-bl-across-switches-is-a-local.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-10-0322-component-copies-fix-the-mirror.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-10-0350-a-found-flag-keeps-a-search-loop-unrotated.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-10-0410-a-constant-register-store-early-in-a-branch-is-its-first-statement.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-10-0435-an-int8-tested-against-a-float-zero.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-10-0441-a-chunks-placeholders-can-be-another-files-inlines.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-10-0451-a-returned-and-is-an-int-an-if-returning-true-is-a-byte.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-10-0453-an-alias-to-a-second-label-breaks-the-nonmatching-link.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-10-0506-a-switch-of-cvector-temporaries-copied-then-changed.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-10-0519-a-test-that-ends-the-function-as-an-early-return.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-10-0547-a-bitfield-copied-with-shl-sar-is-signed.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-10-0603-operand-pairing-follows-the-count-of-inlined-temporaries.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-10-0620-an-or-in-the-early-returns-puts-the-false-block-last.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-10-0726-a-returned-bool-call-as-setne-is-a-ternary.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-10-0808-an-else-if-chain-keeps-the-first-return-true-in-line.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-10-0836-setne-after-a-bool-call-can-be-if-not-return-false-return-true.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-10-0912-a-bool-set-by-a-call-or-false-is-an-if-else.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-10-0945-one-or-anywhere-puts-the-shared-false-block-last.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-10-1050-finding-emitted-inline-copies.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-10-1105-this-and-a-parameter-swap-registers-until-a-call-result-is-a-local.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-10-1130-a-split-range-test-is-two-tests-in-the-source.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-10-1134-vc10-rejects-flt-max-spellings.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-10-1205-steam-agrees-on-a-rewritten-form.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-10-1239-inline-getter-reorders-float-product.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-10-1242-a-draft-that-try-func-all-calls-a-match.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-10-1304-a-loop-of-one-lets-its-calls-inline.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-10-1350-a-field-stored-back-unchanged-is-a-decrement-and-an-inlined-increment.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-10-1350-a-register-pushed-only-around-a-loop-wants-an-if.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-10-1353-a-constant-argument-makes-a-call-inline.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-10-1441-an-hresult-local-compares-with-a-zero-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-10-1506-switch-case-temporaries-dont-share-slots.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-10-1602-a-global-read-at-an-offset-accepts-with-the-wrong-label.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-10-1602-a-value-multiplied-in-twice-wants-two-compound-assignments.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-10-1602-one-call-of-an-inlined-function-stays-a-call.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-10-1603-inliner-weight-is-per-site-not-per-caller-size.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-10-1711-a-statement-after-a-shared-tail-keeps-the-arms-apart.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-10-1721-a-new-member-in-a-shared-class-moves-another-files-registers.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-10-1721-a-product-written-out-in-each-sum.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-10-1745-a-switch-with-no-default-leaves-its-variable-unset.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-10-1849-a-sum-of-squares-follows-the-locals-declaration-order.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-10-1903-a-counter-cleared-at-its-declaration-moves-a-push-past-the-early-returns.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-10-1927-a-negated-product-places-its-fchs-by-how-its-written.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-10-2000-an-inlined-function-with-eh-is-turned-down-before-scoring.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-10-2016-accept-a-vtables-targets-first.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-10-2020-a-clamp-written-twice-keeps-the-int.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-10-2223-a-derived-constructor-that-calls-its-base-is-an-inline-copy.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-10-2240-a-key-copy-named-by-the-wrong-getter-reads-the-wrong-label.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-10-2306-a-bool8-call-stored-in-a-bool-is-test-and-setne.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-10-2306-an-int16-returning-xor-eax-is-an-int-ternary.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-10-2306-two-fabs-in-float-locals-give-the-double-fxch.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-10-2326-a-flag-bit-tested-with-shr-is-an-inline-flag-test.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-11-0158-a-byte-wide-bool-copy-against-its-inlined-uses.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-11-0241-a-reload-order-that-only-the-drafts-header-declarations-give.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-0327-postfx-labels-blur-and-infrared.md` | [What the code does](../decompiling.md#what-the-code-does-game) |
| `2026-11-11-0403-two-ifs-with-the-same-body-and-a-return-are-the-merged-or.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-0425-a-while-loop-before-a-call-keeps-it-a-call-where-a-for-inlines-it.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-11-0435-a-merged-return-follows-the-ifs-polarity.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-0540-an-or-chain-copy-returning-al-is-a-ternary.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-11-0741-a-run-of-copies-belongs-to-the-code-after-it.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-11-0755-comdat-selection-tells-a-files-own-functions-from-its-copies.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-11-0934-parentheses-round-a-float-copy-give-fld-fstp.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1114-the-sdks-idioms-dont-move-the-sunk-pushes.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-1137-a-memset-local-can-align-the-frame.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-1359-a-chained-float-assignment-keeps-it-on-the-fpu.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1359-inline-depth-doesnt-reach-a-callees-callee.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-11-1407-a-negated-float-test-before-an-exit-is-a-positive-test-around-the-rest.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1412-a-draft-ahead-of-a-function-in-its-file-can-be-what-it-needs.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-11-1414-a-pointer-walked-from-a-field-is-an-index-or-a-copy.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-11-1415-an-inline-getter-for-one-operand-sets-a-subtractions-load-order.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1421-the-9044-compiler-leas-a-member-address-from-a-fresh-load.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-1435-a-delete-without-an-if-tests-the-pointer-before-copying-it.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-11-1435-a-getter-whose-return-is-in-parentheses-isnt-reassociated.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1446-a-blocks-locals-take-dead-argument-slots-where-the-functions-dont.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-1446-cl-drops-a-null-test-of-a-pointer-it-has-read-through.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-1459-a-float-cast-on-the-divisor-moves-the-stores-after-it.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1459-an-inlined-calls-argument-is-a-global-until-the-first-call.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-11-1459-and-eax-minus-3-means-a-signed-bitfield.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-11-1502-a-draft-later-in-the-file-can-be-what-an-earlier-function-needs.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-11-1509-a-case-that-returns-keeps-the-shared-tail.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-1509-a-mask-narrowed-after-an-assignment.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-11-1511-fromsubtract-for-operator-minus-turns-a-difference-s-load-order.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1513-a-helper-inlined-everywhere-can-be-found-by-a-functions-twin.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-11-1514-a-counter-zeroed-ahead-of-the-other-initialisers-is-a-while-loop.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-11-1514-a-length-loop-with-its-own-pointer-is-a-for-over-the-pointer.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-11-1514-a-loop-unrolled-into-constant-stores-walks-a-pointer.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-11-1516-a-match-can-need-several-callee-drafts-compiled.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-11-1524-camera-h-members-flip-pad-tuned-functions.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-11-1525-a-getmodelinfo-per-test-keeps-the-flag-loads-apart.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-1525-a-separate-local-for-one-branchs-value-swaps-two-slots-back.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-1526-a-copy-kept-in-memory-means-the-source-is-changed-after.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-1531-a-half-angle-in-radians-is-androids-degtorad-macro.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1535-a-base-class-copied-through-the-stack-is-a-cast.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-11-1537-stack-slots-are-shared-by-scope-not-liveness.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-1538-a-flag-set-where-the-original-sets-it-fixes-registers.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-1538-a-jump-table-needs-case-0-written-out.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-1538-branch-probability-moves-inline-weights.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-11-1538-degtorads-brackets-schedule-the-fmul.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1538-else-if-chain-places-a-shared-return.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-1539-a-product-chain-in-the-originals-factor-order.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1539-a-wrap-loop-over-zero-kept-by-a-self-subtraction.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-11-1540-case-order-picks-which-identical-stores-merge.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-1548-an-alias-row-four-bytes-early-from-an-incremented-index.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-11-1551-a-dead-block-with-only-its-first-call-left-can-be-a-precedence-slip.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-1553-a-branchs-own-vector-keeps-sin-and-cos-in-memory.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-1553-a-callees-nested-return-null-sets-its-inlined-copys-register.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-11-1553-a-positive-pointer-test-stores-an-immediate.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-1553-a-static-const-table-read-in-a-switch-case-folds-to-a-constant.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-11-1553-a-vertex-declarations-offset-is-a-local-beside-the-stride.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-1553-a-while-search-loop-keeps-a-later-inline-a-call.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-11-1553-early-returns-give-a-zero-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-1553-parentheses-round-a-compared-product-move-a-call-cleanup.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1553-tangent-edges-in-a-struct-and-a-cross-product.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1613-a-merged-case-body-still-turns-the-register-rotation.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-1615-a-chained-member-and-local-assignment-takes-a-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-1616-a-member-store-after-an-address-taken-local-reloads-it.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-11-1617-a-bracketed-fov-scale-keeps-its-two-constants.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1618-a-clamp-on-a-local-sizes-the-frame.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-1621-vc10-places-a-branch-that-falls-through-to-the-shared-return.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-1628-a-negation-scaled-to-radians-is-degtorad-of-the-negation.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1629-parentheses-round-the-fade-drop-a-dead-value-with-fxch-fstp.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1638-the-9044-compiler-keeps-a-case-that-shares-default.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-1639-a-sums-operand-order-follows-code-further-down.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1639-removing-android-parentheses-and-wrapping-an-argument.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1642-a-shared-return-can-need-a-turned-test-and-the-else.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-1707-a-setne-on-a-returned-calls-result-means-a-byte-wide-return.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-11-1707-fromsubtract-also-sets-the-order-magnitudesqr-sums-the-squares.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1712-a-list-walk-that-loads-through-the-copy-is-a-for-loop.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-11-1714-a-search-over-parentheses-matched-five-scheduling-drafts.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1716-fromsubtract-sets-an-inlined-dot-products-term-order.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1719-operator-minus-where-android-has-fromsubtract-can-set-magnitudesqrs-order.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1720-a-branch-to-one-of-two-pushes-is-a-call-in-each-arm.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-1744-and-eax-forms-of-a-float-test-against-zero.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-1744-merging-asm-files-gives-own-labels-a-cs-prefix.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-11-1754-a-test-of-bit-31-is-a-shift-unless-the-and-is-signed.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-1822-a-factor-cl-pulls-out-itself-schedules-unlike-one-written-out.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1823-const-float-locals-count-as-valued-locals.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-1824-a-call-written-in-both-arms-hoists-its-argument-load.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-1825-a-hoisted-argument-of-both-arms-needs-its-parentheses-in-both.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1825-parentheses-round-a-macro-or-another-statements-argument.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1827-parentheses-round-a-comparisons-sum-fix-integer-loads-further-down.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-11-1853-parentheses-moves-come-in-pairs-and-the-inverse-mass-sum.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1900-a-guarded-denominator-is-an-if-else.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1900-copy-a-chained-member-from-the-stored-one.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-11-1900-parentheses-round-a-header-getters-division.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1920-an-if-whose-body-is-the-same-return-keeps-its-tests-an-empty-body-doesnt.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-11-1931-a-bracketed-negation-plus-a-constant.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1931-a-clamp-on-a-local-in-its-own-statement.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1931-two-spellings-of-min-stop-the-clamps-jump-threading.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-1938-a-flag-reused-by-a-second-loop-stays-in-memory.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-1938-parentheses-round-a-negated-product-keep-its-neg.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1938-radtodeg-brackets.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-1952-a-bitfield-cleared-after-a-global-read-keeps-its-own-store.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-11-2007-a-pointer-or-null-return-branches-when-the-argument-is-cleared.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-2016-a-callees-single-return-keeps-its-inlined-copys-slot.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-11-2016-android-getmatrix-where-a-draft-reads-m-pmat.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-11-2016-reading-a-field-through-the-array-moves-the-loop-pointer.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-11-2017-a-vector-declared-ahead-of-a-block-of-temporaries-takes-their-slots.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-2054-a-search-loop-that-sets-a-flag-isnt-unrolled.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-11-2100-a-positive-test-round-the-body-keeps-the-second-returns-copy.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-2105-a-flag-returned-from-one-failure-path-is-an-else-if-chain-with-one-return.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-2113-a-reused-locals-slot-says-which-variable-a-later-value-went-in.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-2133-header-parentheses-act-on-every-call-site.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-2204-handlingmgr-h-defines-3-6-before-50.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-11-2211-the-final-return-tests-sense-picks-a-loop-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-2212-two-lone-calls-bracketed-together.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-2220-swapped-memory-operands-show-only-as-data-problems.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-2221-a-step-then-a-while-is-not-a-rotated-do-while.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-11-2221-a-value-written-out-at-each-use-gets-its-own-slot-and-argument-copies.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-2223-a-zero-in-the-files-own-rdata-is-a-function-static.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-11-2306-a-files-listing-compiles-its-drafts-with-nonmatching.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-11-2306-vc6-leaves-statics-and-inlining-alone.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-11-2317-a-made-up-out-of-line-twin-goes-once-the-inlines-copy-is-aliased.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-11-2318-vc6-gives-an-early-null-return-its-own-epilogue.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-2318-vc6-ob1-keeps-calls-the-sdk-objects-keep.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-11-2318-vc6-reloads-a-static-global-and-inlines-rwfreelistdestroy.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-11-2325-vc6-keeps-static-helpers-on-the-stack-convention.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-11-2325-vc6-loads-the-empty-strings-byte-for-a-char-array-cleared-with-quotes.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-11-2330-a-store-before-the-end-with-its-own-return-gets-its-own-epilogue.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-11-2333-vc6-drops-d3dxmatrixa16s-alignment-and-its-frame.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-11-2342-renderware-float-to-int-is-int32fromreal.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-11-2342-vc6-inlines-the-image-copy-helpers-by-itself.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0002-a-16-bit-local-zero-extends-inside-the-loop.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0012-vc6-an-inlined-helpers-locals-want-their-initialisers-at-the-declaration.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0012-vc6-old-9044-epilogue-notes-were-early-returns-and-per-branch-calls.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-0020-a-block-local-copy-declared-at-the-top-keeps-its-stores-together.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-0020-component-assignments-instead-of-the-constructor-swap-a-product.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-0022-vc6-for-increments-order-the-induction-updates.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-12-0022-vc6-lays-out-the-if-arm-first.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-0022-vc6-sum-and-store-orders.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-0024-a-vc6-caller-can-need-a-callees-definition-above-it.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0024-vc6-folds-a-division-by-a-constant-at-full-precision.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-12-0024-vc6-follows-the-sdk-macros-brackets.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-0024-vc6-merges-a-setter-macro-written-in-each-branch.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0024-vc6-moves-code-with-a-statements-place.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-0025-a-global-read-before-the-first-call-is-a-local-at-the-top.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0026-vc6-orders-a-float-sums-terms-itself.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-0029-vc6-shares-a-loops-failure-with-the-flag-test-after-it-through-a-break.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-0030-vc6-list-walk-returns-from-inside-the-loop.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-0031-xor-before-a-16-bit-load-from-the-conditionals-arm-order.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-0039-an-inline-that-calls-back-into-its-caller-stays-a-call-there.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0040-vc6-inlines-a-static-with-one-call-site-whatever-its-size.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0048-vc6-pushes-a-calls-arguments-in-each-branch-when-each-branch-has-the-call.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-0056-vc6-a-cl13-written-out-macro-can-be-what-stops-its-callers-inlining.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0102-a-callee-defined-after-its-caller-is-inlined-before-its-own-inlines.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0107-a-whole-vector-copy-flips-later-products.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-0107-float-zeroes-from-memsets-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0107-vc6-inlines-a-function-whose-loop-is-a-call-to-an-inlined-helper.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0108-a-helpers-own-copy-can-match-in-a-form-its-inlined-copies-dont.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0108-an-index-stepped-down-in-place-keeps-its-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0108-vc6-a-written-out-level-of-a-recursive-static-is-a-call-in-the-source.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0116-a-repeated-term-bracketed-at-every-copy.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-0119-vc6-a-single-call-static-is-kept-once-the-caller-has-inlined-enough.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0120-bracketed-dot-products-fix-an-unrolled-loops-term-order.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-0128-a-bracketed-float-member-argument-is-copied-through-the-x87.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-0128-a-constant-pair-in-the-files-rdata-can-be-class-statics.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-12-0128-a-frame-layout-difference-can-be-a-different-argument.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0128-an-array-initialiser-after-the-other-stores-shares-a-zero-register.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-0128-assignments-at-the-top-of-each-branch-keep-a-variable-in-memory.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0129-a-header-loop-inlines-with-the-index-it-steps.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-12-0136-a-new-member-can-replace-an-alignment-pad.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-12-0146-definition-order-only-counts-inside-a-call-cycle.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0157-a-real-function-inside-another-files-run-is-a-header-inline-so-skip-it-for-the-files-place.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-0208-vc6-a-cleanup-loop-that-decrements-first-is-a-pre-decrement-test.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-12-0209-vc6-an-inlined-copy-can-decide-a-store-order-the-standalone-doesnt.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-0210-vc6-schedules-a-loop-of-stores-apart-from-the-same-stores-written-out.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-12-0217-vc6-rotates-a-for-ever-loop-but-not-while-true.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-12-0221-vc6-a-flag-set-from-a-helpers-result-shares-its-eax.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0221-vc6-calls-statics-defined-below-the-caller-once-its-inlining-runs-out.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0226-a-flag-and-a-ternary-move-an-if-arm-out-of-line.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-0226-vc6-folds-n-greater-than-1-into-the-loops-first-test-but-not-n-ge-2.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-12-0226-vc6-lays-out-the-frame-by-the-block-a-local-is-declared-in.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0226-vc6-sets-a-register-for-a-float-flag-tested-later.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-0229-a-big-callee-is-turned-down-before-scoring-whatever-its-eh.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0229-dead-stores-come-back-when-the-locals-address-goes-to-code-cl-drops-later.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0241-returns-that-fall-through-decide-which-copy-of-a-tail-is-kept.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-0243-a-missing-copy-points-at-the-emitters-source.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0244-a-copys-name-from-its-references-alias-rows.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-0253-vc6-statement-order-around-calls-and-where-a-zero-register-is-free.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-0303-a-row-that-ends-without-a-ret-is-split-from-the-next.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-0308-a-reference-to-the-matrix-lets-cases-tail-merge.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0308-a-retry-written-as-continue-stops-address-hoisting.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-12-0308-comparison-sides-decide-the-cmp-operand-order.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-0308-defining-a-called-function-reorders-the-files-compile.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0308-naming-the-equal-parameter-keeps-it-live.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0315-a-loop-with-its-own-counter-swaps-base-and-index.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0319-vc6-bracketed-products-order-a-matrix-sums-terms.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-0320-sdk-macros-and-pc-only-statements-in-renderware-near-misses.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0320-vc6-a-clamped-value-in-a-local-and-the-first-local-frees-its-arguments-slot.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0320-vc6-one-copy-of-a-tail-two-arms-share-is-a-flag-tested-after-them.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-0331-cl-13-raises-an-inline-s-cost-once-the-caller-has-grown.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0356-vc6-a-cl13-forceinline-helper-inlines-what-the-original-calls-from-it.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0406-a-lea-base-is-cl-s-operand-order-not-the-sources.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-0406-cl-13-ignores-where-a-scalar-local-is-declared.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0407-a-shared-call-block-loads-ecx-before-the-last-push.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0418-a-redundant-return-keeps-an-early-exit-from-shrink-wrapping.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-0419-vc6-inlines-an-inline-function-defined-after-its-caller.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0424-vc6-base-and-index-ignore-the-sums-form.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-0426-a-draft-whose-code-matches-can-still-differ-in-its-strings.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-12-0426-vc6-a-flag-compared-with-true-keeps-true-in-a-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0426-vc6-a-search-result-tested-again-puts-the-shared-tail-after-the-found-arm.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-0442-vc6-a-value-read-once-into-a-local-sets-a-loops-induction-pointers.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-12-0442-vc6-cses-a-subtraction-written-in-both-arms.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-0442-vc6-static-inline-inlines-where-plain-static-is-called.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0457-one-call-per-group-of-arms-is-a-result-test-after-them.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-0517-implicit-constructors-are-emitted-late-explicit-ones-in-the-head-run.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-12-0600-vc6-inlined-helpers-locals-get-a-frame-region-each.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0601-vc6-near-misses-arithmetic-and-loop-forms.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-0623-vc6-sdk-macro-brackets-round-lone-operands-set-x87-load-order.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-0624-vc6-statement-order-stops-a-cross-jump-between-cases.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-0625-vc6-a-bsp-stack-counter-initialised-where-declared.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0643-a-global-arrays-definition-emits-its-classs-generated-constructor.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-12-0644-copies-already-emitted-found-by-aligning-the-objects-order.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-0651-a-third-pair-of-brackets-is-not-the-second.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-0733-vc6-fields-in-function-level-locals-computed-ahead-of-their-conversions.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0734-vc6-sdk-conversion-macros-straight-into-the-destination.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-0735-vc6-an-inline-budget-the-original-runs-out-of.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0740-copies-only-a-draft-emits.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-0741-an-unused-local-still-emits-the-inlines-copy.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-0750-copies-emitted-out-of-the-originals-order.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-0804-vc6-an-array-member-indexed-by-a-variable-through-a-local-for-the-array.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0805-a-copy-the-object-emits-in-another-form-means-the-headers-body-is-off.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-0805-any-declaration-camera-cpp-gains-flips-process-dw-cammancam.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-0815-a-function-defined-ahead-with-string-literals-moves-a-symbol-number-pad.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-0816-vc6-a-counter-whose-address-is-taken-keeps-the-imul-by-the-index.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-12-0819-vc6-a-pointer-read-through-the-macro-is-copied-first.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0826-shared-byte-copies-placed-by-elimination.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-0850-a-conversion-moved-into-an-inline-reorders-a-later-product.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-0900-a-sweep-that-skips-matched-names-misses-a-files-own-static-copy.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-0911-vc6-a-case-result-returned-once-saves-its-register-in-the-case.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-0912-vc6-statement-placement-decides-pointer-steps-and-zero-registers.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-0913-batched-variants-change-vc6-inlining.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-1005-vc6-flag-or-assigned-and-tail-under-a-later-test.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-1008-copy-sweeps-indexed-on-relocated-bytes-missed-global-getters.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-1009-process-dw-cammancam-flips-on-an-added-inline-not-a-count.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-1049-the-md5-object-is-prebuilt.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-1050-patched-functions-have-no-steam-row.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-1050-vc6-inlined-helpers-result-set-in-each-case.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-1051-try-func-passes-a-relocated-getter-against-a-plain-immediate.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-1052-process-dw-cammancam-flips-on-a-plain-declaration-in-vehicle-h.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-1101-stepping-pointer-keeps-a-second-induction-pointer.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-12-1121-vc6-pushes-a-size-both-arms-pass-ahead-of-the-test.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-1142-vc6-padding-a-setter-measures-the-inline-budget.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-1215-vc6-a-cl13-do-while-behind-a-test-is-a-for-loop.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-12-1222-a-local-set-null-again-in-the-skipping-branch.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-1222-explicit-template-instantiation-changes-inline-scores.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-1222-vc10-differences-name-source-changes-for-cl-13-drafts.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-1223-steam-has-other-source-for-some-functions.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-1224-vc10-reads-the-matrix-twice-through-the-uncast-pointer.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-1227-vc6-a-constant-argument-pushed-ahead-of-a-calls-arguments-is-a-nested-call.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-1227-vc6-not-less-than-is-test-ah-5-greater-or-equal-is-and-eax-100h.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-1242-vc6-an-append-at-the-search-index-and-a-null-declared-first.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-1256-vc6-a-pointer-null-at-its-declaration-keeps-an-argument-in-ebp.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-1259-vc10-keeps-times-180-over-pi-as-two-operations.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-1306-vc6-a-c0-only-float-test-is-the-other-arm-first.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-1309-a-bracketed-dotproduct-replaces-lone-call-brackets.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-1323-a-byte-clamp-as-one-conditional-per-arm.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-1323-a-failing-test-jumps-into-a-later-tests-retest.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-1323-a-reset-hoisted-out-of-its-if-moves-this-to-ebx.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-1323-normalised-scores-hide-which-global-is-read.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-1327-brackets-replace-a-sub-expression-local.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-1331-a-no-op-float-cast-is-redundant-brackets.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-1334-a-call-before-a-join-keeps-its-own-stack-adjust.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-1357-a-case-split-off-after-its-label-group.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-1358-an-inlined-same-file-callees-shape-sets-its-callers-code.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-1359-a-loop-that-counts-at-its-top.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-12-1400-combinations-the-one-step-searches-miss.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-1408-a-static-initialiser-drops-zero-stores-its-standalone-constructor-keeps.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-12-1410-a-by-value-returns-default-in-the-switch.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-1411-class-static-const-floats-are-read-from-memory-wherever-defined.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-12-1413-a-cvector-blend-with-the-t-term-first.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-1414-a-data-tweak-read-once-into-a-local-sets-a-dot-products-term-order.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-1414-brackets-in-a-helpers-return-schedule-its-inlined-integer-loads.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-1419-a-never-taken-arm-left-out-puts-a-constant-in-a-register.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-1427-a-bound-decremented-alongside-its-count-is-a-decrement-after-the-inner-loop.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-12-1427-a-constant-android-keeps-in-a-local-read-from-data-is-a-function-static.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-12-1427-an-increment-in-memory-is-the-last-statement-of-its-block.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-1438-a-later-locals-signedness-turns-an-earlier-loops-base-and-index.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-1444-a-workaround-for-a-count-flip-goes-once-the-function-stops-depending-on-the-count.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-1446-independent-store-order-decides-tail-merging-and-registers.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-1459-template-member-copies-come-out-class-by-class.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-12-1503-parentheses-round-one-factor-keep-it-loaded-first.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-1518-a-loop-step-written-before-the-call-in-each-continue.md` | [Loops](../decompiling.md#loops-loops) |
| `2026-11-12-1519-a-redundant-false-keeps-the-return-constant.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-1520-a-float-initialised-at-its-declaration-gets-a-memory-home.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-1520-a-returned-vector-is-copied-load-all-first-only-into-a-local-that-doesnt-escape.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-1520-a-width-local-vs-the-macro-written-out.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-1529-a-float-comparison-through-two-const-locals.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-1530-a-flag-tested-negated-first-is-threaded-into-each-case.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-1537-a-folded-initialiser-still-writes-its-constructor-copy.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-12-1538-memsets-hoisted-to-the-top-of-a-one-block-function.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-1539-a-yoda-null-test-keeps-an-inline-test-apart.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-1540-a-positive-test-separates-a-shared-constructor-call.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-1545-an-arm-laid-out-inside-a-later-loop-is-a-threaded-second-test.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-1546-a-function-local-static-is-loaded-ahead-of-a-store-through-this.md` | [Globals and constants](../decompiling.md#globals-and-constants-data) |
| `2026-11-12-1547-a-pointer-stored-first-is-one-the-next-statement-reads-back.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-1612-cl13-additionaloptioninput-add-order-is-not-a-period-4-count.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-1636-brackets-round-an-argument-place-a-calls-argument-pop.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-1811-brackets-round-a-member-through-two-pointers-load-it-first.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-1823-mov-eax-for-a-short-return-means-a-local.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-1824-a-retyped-function-or-static-renames-its-symbol.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-1904-a-register-swap-can-be-the-same-variables-doing-something-else.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-1943-one-or-test-keeps-a-shared-return-true.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-2022-vc6-an-explicit-compare-with-zero-is-the-inliners-one-node-more.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-2049-vc6-reassociates-a-signed-or-chain-and-keeps-an-unsigned-ones-order.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-2136-bare-ret-atexit-initialisers-keyed-at-od.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-2138-merged-cases-still-set-which-copy-a-third-case-keeps.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-2139-a-flag-checked-once-orders-the-two-returns.md` | [Conditions, switches and branch layout](../decompiling.md#conditions-switches-and-branch-layout-flow) |
| `2026-11-12-2140-a-mov-between-two-counters-means-the-shift-loop-has-its-own.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-2152-header-inline-definitions-count-more-than-declarations.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-2155-a-slot-one-byte-past-a-moved-function-starts-with-its-tail.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-2204-a-first-definer-filter-by-minimum-address-misses-copies.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-2204-loadstats-is-count-fragile-and-header-declarations-dont-always-spare-the-pads.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-2212-friend-declarations-count-in-the-symbol-buckets.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-2212-unconfirmed-bit-getters-can-be-negated.md` | [Classes, vtables and exception handling](../decompiling.md#classes-vtables-and-exception-handling-classes) |
| `2026-11-12-2212-yoda-strcmp-in-an-inline-keeps-the-int.md` | [Statement and expression order](../decompiling.md#statement-and-expression-order-order) |
| `2026-11-12-2235-a-value-left-deep-on-the-x87-stack-is-a-named-local.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-2235-a-visible-callee-body-repacks-its-callers-stack.md` | [Registers, locals and the stack frame](../decompiling.md#registers-locals-and-the-stack-frame-locals) |
| `2026-11-12-2235-an-early-return-after-a-call-orders-its-this-push.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-2252-an-inline-used-only-inside-another-inline-gets-a-copy-too.md` | [Calls and inlining](../decompiling.md#calls-and-inlining-calls) |
| `2026-11-12-2252-the-first-game-object-has-locale-h-s-dummy-so-it-was-built-with-unsigned-char.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
| `2026-11-12-2332-a-constructors-arguments-reference-y-before-x.md` | [Floats](../decompiling.md#floats-floats) |
| `2026-11-12-2353-invented-inline-getters-cost-symbol-count-room.md` | [The build, the tools and the toolchain](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) |
