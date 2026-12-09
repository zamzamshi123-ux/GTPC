# VC6: a pointer argument loaded ahead of the call's other arguments was read into a local first

Family: calls

**Symptom:** in a RenderWare call like `f(type, mem, sector->vertices, count, stride)`, VC6 loads the arguments right
to left as it pushes them, so `sector->vertices` comes after the stride and count loads. The SDK object loads the
pointer first: its scratch registers along the push sequence are one round-robin turn on from ours (stride `ecx`, count
`edx`, pointer `eax` against our `eax`, `ecx`, `edx`). When one argument is a `?:`, ours computes the `?:` before every
other argument, while the SDK object loads the pointer argument ahead of the `?:` test. Whether the whole registers
are swapped can also follow from this: a `?:` in the call adds three blocks that a value used after it is live through,
which in D3D9WorldSectorDefaultInstanceCallback (75e5e0) cost the instance offset the priority it needed against the
pre-light loop's instance pointer (120 against 126). That gave the ebx/ebp swap of the rwcol and rwsweep notes.

**Try:** read the pointer into a local of its own just ahead of the call (`const RwV3d *pos = sector->vertices;`), as
the same function already did for the pre-light colours. 75e5e0 matched with one per call (positions, normals, both
texture coordinate sets, tangents). A cast, the pointer read through `object` again, or the `?:` turned into an index
don't do it. A greedy volatile search found the tangents' line first: reading that pointer into a local fixed that
part. The search then showed the pull on the colouring as a large drop at any `has*` flag read.
