# A bracket is honest as one pair or as the SDK's own macro text, and a pad only when nested or counted, whatever the bytes need

Family: order

**Symptom:** a matched function has brackets no reader needs, and its comment says cl 13 or VC6 needs them for the
bytes, sometimes citing libGTASA's columns as well. Is each one backed, plain code, or a pad that keeps a FAKEMATCH tag?
Round 4's three audits of bracket fixes each answered part of it: aud65 (#4161) on #4156's CameraSync brackets, aud68
(no PR) on #4159's roadsign macros, and aud70 (no PR) on #4162's skin blends. Together they give one standard.

**Try:** ask three questions of each bracket, in this order.

1. *What do the columns back?* Only its position. libGTASA's columns show where characters sit, never how many brackets
   fill the room in front of an operand. A continuation line's indent doesn't show in the rows, so the count on a split
   line isn't constrained at all. Before calling a count column-backed, fit a one-pair form padded with spaces through
   colfit. aud65: CameraSync's landed `0.5f + ((((scale * (camera->viewOffset.y)))))` and `0.5f + (   scale *
   (camera->viewOffset.y))` give the same 33 rows and instructions
   ([11-26-0033 counts](2026-11-26-0033-libgtasas-columns-pin-a-brackets-position-never-a-count-so-fit-a-one-pair-whitespace-padded-form-before-calling-a-count-backed.md)).
2. *Is it the SDK's own text?* In RenderWare code, bracketing that matches the SDK's macro text verbatim is honest,
   even where the columns can't see it. The SDK's macros bracket every member read of a macro argument:
   RwV3dDotProductMacro (rwplcore.h:4717-4720) is `((((( (((a)->x) * ((b)->x))) + ( (((a)->y) * ((b)->y))))) + (
   (((a)->z) * ((b)->z)))))`, which also groups the first two terms. RwV3dAddMacro (4675) has `(((a)->x) + ( (b)->x))`
   and RwV3dScaleMacro (4693) `(((a)->x) * ( (s)))`. SCALE_VERTEX's `((a)->x) * ((s)->x)` in CreateRoadsignAtomicA
   (main's CustomRoadsignMgr.cpp:148, #4159) is the dot product's inner text. aud68's control without those brackets
   fits the same 109 rows, so the columns don't back them, but the SDK's style does, one pair per member read. aud68
   judged them honest. The skin blends' leaf reads `((_in)->y)` and `((_m)->_32)` and their first-pair grouping `(a +
   b) + c` (main's skind3d9generic.c:34-40) are the same text (aud70).
3. *Is it nested or counted?* Being needed for the bytes doesn't make a bracket a pad. aud70 removed each bracket #4162
   added, one at a time on the merged tree, and every removal broke the bytes, by 4 to 74 bytes. Every one is still
   plain: a single pair round a product, a single grouping of a sum's first two terms, or a leaf member read in the
   SDK's style. What makes a pad is its shape: several pairs nested on one subexpression (#2302's seven, CameraSync's
   four round each scale product), or a number of pairs that is there only to pay a count (CameraSync's paren nodes for
   VC6's scheduler). A single pair a reader follows without the comment is the bracket the 2026-11-24 ruling calls
   readable, whatever it does to the bytes
   ([11-25-1543](2026-11-25-1543-single-bracket-pairs-that-pay-a-scheduler-count-are-plain-code-and-only-nodes-ahead-of-the-cut-in-stream-order-count.md)).

Applied, the three audits came out like this:

- **#4156 (CameraSync, bacamera.c).** The SDK macros and `-RwV3dDotProduct` are backed and stay. The nested counts are
  VC6's: aud65 put `FAKEMATCH (#2291)` back on them (main's bacamera.c:201 and 337) and reopened #2291.
- **#4159 (CreateRoadsignAtomicA).** The member brackets and the `do { } while (0)` wrapper are plain, under the landed
  note (aud68).
- **#4162 (the skin blends).** The groupings, product pairs and leaf reads are plain, with no tag (aud70). #4162 even
  removed one nested pair, Blend1Weight's `((m21*x))`.

A comment that says the brackets were found by search and are needed for the bytes is documentation, not disguise. A
comment that says the columns place a count when they don't is wrong: #4156's said that, and #4161 corrected it.

Outside SDK macro text, a single leaf pair is honest by the third question alone. Blend1Weight's inline
`(originalNormals->z)` (main's skind3d9generic.c:193) is the macro's read without its argument-hygiene pair, the kind
fma accepted in #4033. Such a pair isn't inert in VC6: round a member read at a nonzero offset it is a paren node that
outranks every plain read, so it decides which operand a product loads, as a volatile read would (b2w). That is what
the bytes use it for, and it stays honest by the same rule. v6r's search for #2799 held itself to a stricter space
(product pairs, one grouping per sum, operand and term order, no leaf pairs). b2w added the SDK-style leaf member pair
as a knob, and nothing nested or padded
([11-26-0320 term order](2026-11-26-0320-vc6-ranks-a-product-by-its-operands-classes-and-where-no-natural-order-bracketing-ranks-a-sums-terms-right-only-term-order-can.md)).
