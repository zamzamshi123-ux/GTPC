# 2026-11-13: looking for the dropped float copies behind six capped drafts' region shifts (rgn2)

**Done:** followed #2139's measured region shifts (ScanWorld 554fe0 +24 nodes, ProcessAIHeli 4fee20 +6, sub_45d060 2
fewer) and checked the three unworked capped drafts (UpdateCarOnRails 436540, sub_70fae0, DoHeadLightBeam 6e0e20) for
natural forms that move their region breaks. Nothing matches, and no draft is closer in code. Each of the six has a
note on top of its comment.

**Learned:** what leaves a `#615` node (symptom 2026-11-13-0612, measured in scratch files): a bracket pair round float
arithmetic, a float named for a single use (`float t = a + b; x = t * c;`, also when it's declared first and
assigned), a vector temporary assigned into an existing vector (`v = a - b;`: two, for Y and Z), a `(float)` cast of a
double expression, and an inline helper's `const float &` parameter. A float used twice, an initialised vector,
member-by-member stores, `* 1.0f` and double constants leave none. So "dropped copies" means any value cl forwards from
a name or a return to its single use.
- sub_45d060: `RwV3d v = {...}; Forward = v;` (or a CVector filled member by member) removes exactly #2139's two nodes
  with the same instructions, but gives 21 bytes. The original's order needs Right.y's store in the second region and
  Right.z's load ahead of tx's there, and tx's load ranks higher (13 successors) wherever the break falls. The region
  count alone isn't the cause.
- ProcessAIHeli: four single-use splits (DotProduct or AudioLog10 stored first) add one node each, and with two brackets
  they make the six, giving 13 bytes against the 7 that six brackets give. None reads like the original's code.
- ScanWorld: no form of the four 300-unit lines, of Vector.h's `operator*(v, f)` or of the 0.2f lines changes their 16
  `#615`s.
- UpdateCarOnRails and sub_70fae0 aren't region cases. DoHeadLightBeam is probably one (its last region needs to start
  earlier), but its block has no scalar float arithmetic to bracket, so its count can't be measured cheaply.

**Next:** measuring a count in a block without scalar arithmetic needs a node that changes no code. A single-use named
copy of an existing float might be one (untested). For 45d060, look for what gives the RwMatrix copy's loads fewer
successors. Helpers: helpers/rgn2/ (c615.py counts `#615` per function in a log; t615-t619.cpp are the scratch tests;
hv.py scores Vector.h variants).
