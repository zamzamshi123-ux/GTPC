# A failed search that jumps to the epilogue returning the pointer is a test round the stores

Folded into docs/decompiling.md#tests-and-branches on 2026-11-15.

Family: flow

**Symptom:** a function that searches for a slot in several fallbacks, then fills it in and returns it. When the last
fallback finds nothing, the original jumps to the function's one epilogue, whose `mov eax, esi` returns the (null)
pointer; Android's `if (pCP == NULL) return NULL;` gives an epilogue of its own with `xor eax, eax` ahead of the stores,
and every jump to the stores lands 6 bytes off. Seen in `CCheckpoints::PlaceMarker` (722c40), 173 bytes off.

**Seen:** the last fallback's store under a positive test, and the stores under a second test of the same pointer,

```cpp
            if (pCP != NULL)
                pCP->m_nType = 257;
        }
    }

    if (pCP != NULL)
    {
        pCP->m_fCameraRange = fCamRange;
        ...
    }

    return pCP;
```

took it to 2 bytes (an unrelated load order). cl threads the found paths past the second test. `if (pCP != NULL) ...;
else return pCP;` was 13 bytes off, and the early return kept with the test round the stores 173.

**Try:** where the original's failure path reaches the shared epilogue and returns the register the pointer is in, put
what uses the pointer under a test of it and return it once at the end.
