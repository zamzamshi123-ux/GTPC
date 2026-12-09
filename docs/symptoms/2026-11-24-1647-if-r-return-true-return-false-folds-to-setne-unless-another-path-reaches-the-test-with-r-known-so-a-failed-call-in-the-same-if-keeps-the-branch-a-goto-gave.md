# `if (r) return TRUE; return FALSE;` folds to setne unless another path reaches the test with r known, so a failed call in the same if keeps the branch a goto gave

Family: flow

**Symptom:** the original tests a result flag with a branch to a shared `return TRUE` elsewhere in the function, but
cl 13 folds every goto-free spelling of the test (`if (result) return TRUE; return FALSE;`, `return result;`) into a
`setne`. So the draft keeps a goto to the other exit, tagged as a shaping goto. In D3D9RasterClearGeneric (4caea0,
Game/RwStuff/d3d9raster.c) the normal/texture case had an early `return FALSE` for a failed lock and
`if (result) goto done;` to the zbuffer case's TRUE exit (#2726).

**Try:** let another path reach the test with the flag already known. rwv (#4089) set `result = FALSE;` ahead of the
lock and put the locked work inside the lock's success block, followed by the plain test (d3d9raster.c:1301-1415):

```c
result = FALSE;

if (_rwD3D9RasterLock(&pixels, _RwD3D9CurrentRasterTarget, rwRASTERLOCKWRITE))
{
    /* the fills; result = TRUE; the unlock */
}

if (result)
{
    return TRUE;
}

return FALSE;
```

The failed lock's path reaches the test with result known to be FALSE, so cl threads it straight to the FALSE exit.
The test stays a branch to the shared TRUE exit, as in the original, and the goto and its label are gone with the same
bytes. With the new block, `if (!result) return FALSE; return TRUE;` is 4 bytes off and `return result;` 277. So
cl 13 makes `if (r) return TRUE; return FALSE;` a setne only when nothing else joins the test. The volatile pixels
read in the same block stays tagged: plain `pixels` is 353 bytes off, and ten other spellings are 353 to 1415. Kit:
`~/.cache/gtasa-pc/fm/rwv/kit/par.py` runs try-func on about 30 variants in 30 s, on scratch copies of the file.
