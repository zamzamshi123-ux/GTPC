# 2026-11-10: CTaskComplexDiveFromAttachedEntityAndGetUp's deleting destructor

**Done:** 492ef0, `??_GCTaskComplexDiveFromAttachedEntityAndGetUp@@UAEPAXI@Z`, from TaskCollisionResponse.cpp, which already
emits it.

**Learned:** the class's constructor, `Clone` and destructor copies next to it (492e20, 492e70, 492f10) are the inline ones
Android has in its header, where ours are out of line in TaskCollisionResponse.cpp. The constructor compiles with exception
handling the original's hasn't, and the destructor fails the name check on the vtable's `?clone@...` label, so they stay in asm.
Making them inline in TaskCollisionResponse.h could change the code of the three callers in EventHandler.cpp and script9.cpp,
which wasn't tried.
