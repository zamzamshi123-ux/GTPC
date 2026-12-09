# 2026-11-22: #3750 (ord2a) osw.cpp's and Vehicle.cpp's definitions in the original's emission order

**Done:** moved function definitions (whole, with the comments right above them, nothing else changed) in osw.cpp
(30 out of place to 3) and Vehicle.cpp (109 to 63), two of the files ord left in #3750. No declaration was added and
no byte of the build changed; every gate passed. The before and after counts of `link7.py --compare` are in the pull
request.

**Learned:** ord's order search was slow on Vehicle.cpp's 172 functions because it tried every function at every
place; trying each only next to its callers, callees and address neighbours, seeded from the hold-back model's best
start, gets the same kind of result in seconds
([symptom](../symptoms/2026-11-22-0113-the-order-search-takes-seconds-when-seeded-and-limited-to-a-functions-neighbours.md)).
osw.cpp's reorder hadn't compiled because the splitter took `extern "C" char **GetVideoModeStringArray_()` for an
`extern "C"` block and left it in place while its callee moved below it: the original needn't have had a forward
declaration, and none was added.

**Next:** Camera.cpp, hud.cpp and QuadTree.cpp are in their own pull requests (ord2b, ord2c).
