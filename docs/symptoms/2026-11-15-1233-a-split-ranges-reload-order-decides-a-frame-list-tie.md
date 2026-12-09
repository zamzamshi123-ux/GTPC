# A split range's reload order decides a frame-list tie

Folded into docs/decompiling.md#the-stack-frame on 2026-11-15.

Family: locals

**Symptom:** two spilled variables of the same size and reference count sit in each other's frame-list places, and
right after a block where both were spilled their reloads come in the other order (`CCam::Process_DW_BirdyCam`
51b850: ours `mov esi, [curTime]; mov edi, [this]`, the original `mov edi, [this]; mov esi, [curTime]`, with `this`
alone at 0xa8 and curTime sharing tv1609's slot). The list puts the one that reached its count first ahead, and the
reload is each one's second reference, so the reloads' order is the list's order.

**Try:** read the colour log's `dropped` lines: the dropped ranges are split in the order they're coloured (prio,
highest first), each split piece takes the next range number (`node ... id=113 _curTime$`, `id=114 _this$`), and the
reloads at a block's end go in that order. So the variable whose reload the original has first needs the higher
colouring priority (51b850: this -402 against curTime -293, needs the reverse). Replay the frame with the order
swapped in `frame-model.py`'s packing to see whether that alone gives the original's slots before looking for a form.
