# ProcessArrestCamOne follows two symbols' buckets, and its windows aren't single crossings

Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.

Family: locals

**Symptom:** `CCam::ProcessArrestCamOne` (518500) swaps `mov eax, nUsingWhichCamera` and `mov esi, [esp + 1Ch]` at its
loop's latch when the three-argument `CCamera::IsSphereVisible` becomes a Camera.h inline (docs/symptoms/2026-11-12-1651):
the inline puts 15 more symbols ahead of `TheText`, whose constant temporary goes from bucket 55 to 6.

**Seen:** the function's unused (`refs=0`) temporaries are the float 42.0 (bucket 0), `TheCamera` (6), 5000 and 8 (8), the
`BUSTED` string (10, its number set by the declarations ahead of the function in Camera.cpp), 0.3f (13), `TheText` and
-129 (63). Both `TheText` and the string decide it, and not as one crossing each. With `void zzPadN();` lines ahead of
text.h's include (which moves both by N) and text.h at four places in the include block, written as TheText/string:

- breaks: 6/10, 63/16, 63/29, 50/3, 39/5, 10/10;
- matches: 55/59 (main), 57/10, 62/15, 0/17, 9/26, 12/29 to 30/47, 40/57, 40/6, 41/7, 44/10, 56/22, 62/28, 53/10, 46/10.

So `TheText` breaks at 63 (let go after -129) and at 6 (after TheCamera, before 5000), but at 0 (let go first of all,
before 42.0) it's fine; the string breaks at 3 and 5 (between 42.0 and TheCamera) but not at 6, 7 or 10. Within a bucket
the newer temporary (higher `id`) goes first, so at bucket 0 `TheText` (id 11) goes before 42.0 (id 2), and at 6 after
TheCamera (id 20). A wrap round 63 to 0 isn't the same order: 63/16 breaks and 0/17 matches.

**Try:** for a function that depends on two symbols, log both (`tools/logging-cl.py ... /d2Fgout.log` for the
`constant` lines) and measure each window with pads that move one of them: pads ahead of the header that declares the
global move both, pads between that include and the function move only the string. On the main of the time, text.h after
PostEffects.h (TheText 44, string 10) kept both, with room for 18 more symbols ahead of the include block (+19 breaks) and
4 fewer (-5 breaks); right after messages.h it was +5. On a later main (pa2, docs/symptoms/2026-11-13-0054), right after
messages.h (TheText 14, string 32) has room for 30 more and 7 fewer, so text.h is there, Android's neighbour.
