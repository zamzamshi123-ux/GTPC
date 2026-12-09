# A dead flag block keeps a masked int's dword `and`, but gives it a memory home

Family: locals

**Symptom:** the original tests a flag as a dword in the next scratch register, `mov ecx, [m]; and ecx, 1; test cl,
cl`, where every source form gives `test byte ptr [m], 1` or `mov al, [m]; test al, 1`, and the scratch registers
after it are one turn off. `Resolutions` (745920, osw.cpp), 18 masked instructions.

**Seen:** a second use of the masked int that outlives the narrowing keeps the dword load and the `and`. A dead flag
block (folded late) is one:

```cpp
        RwInt32 nExclusive = vm.flags & rwVIDEOMODEEXCLUSIVE;
        {
            bool bDebug = false;
            if (bDebug)
                numModes = nExclusive;
        }
        if ((bool)nExclusive && vm.width >= 640 && vm.height >= 480)
```

This loads it into `ecx` as a round-robin pick, and every scratch register after it is the original's (18 -> 2 masked).
But the value is live into the dead block, so it gets a memory home: `mov [esp+8], ecx` (aspect's slot) where the
original has `test cl, cl`, and the `je` takes the `and`'s flags. A second live test of the int later in the `&&`
chain does the same with no dead block: the second test is folded, and the int stays in a frame slot. With
`(RwUInt8)nExclusive` tested there's no store and the shape is right (`and eax, 1; test al, al`), but the int is a
coloured range then (`node ... _nExclusive$ prio=64 free: eax ecx edx ebx`, eax picked) and takes no turn. A dead read
of the expression itself, or an unused live copy of the int, is removed before the narrowing (no change).

**Try:** when a narrowed test needs its dword back, a dead flag block reading the int gives it, and the store it
leaves says whether the value's live range reached the block. Not exact anywhere yet.
