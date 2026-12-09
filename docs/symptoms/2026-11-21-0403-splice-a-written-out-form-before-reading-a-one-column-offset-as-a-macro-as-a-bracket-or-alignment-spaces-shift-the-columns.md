# Splice a written-out form before reading a one-column offset as a macro, as a bracket or alignment spaces shift the columns

Family: tools

**Symptom:** libGTASA's columns for an expression are spread over its tokens, so it was written out, but the written
form that gives cl's bytes comes out one column short of them by hand count, and the conclusion is that no written form
fits and an invented macro stays. Interior.cpp's `MINUS_HALF(a)` (`(-(a) * 0.5f)`, real name unknown): rows 1124-1126
(PlaceObject, 5934e0) and 1812-1814 (GetTileCentre, 591bd0) have five or six columns over the expression, where the
macro puts them at its name ([11 13 40]); with the indentation evened out, p3b counted `(-m_box->m_width * 0.5f) + x`,
the form cl needs (#759), at [11 14 15 30 38] against libGTASA's [11 14 15 31 39].

**Try:** splice the form into Android's file and compile it with r15c before reading the offset (cnr, #3660). The
splice gave GetTileCentre's columns exactly, and PlaceObject's once its three `Translate` arguments have their `*`s
aligned: the bracket ahead of the neg and the alignment spaces were the column p3b's count missed. The macro went,
same bytes:

```cpp
    centre->x = (-m_box->m_width * 0.5f) + x + 0.5f;
    centre->y = (-m_box->m_depth * 0.5f) + y + 0.5f;
    centre->z = (-m_box->m_height * 0.5f);
```

A shift that only starts partway along the line, as here, is a character there (a bracket, a space), where a uniform
shift over a block is its indentation
([11-21-0240](2026-11-21-0240-a-uniform-plus-1-before-the-code-in-a-case-body-is-the-originals-deeper-case-indent.md)).

**The aligning spaces (aud13, #3669):** in PlaceObject (1124-1126) and PlaceFurniture's two `Translate` calls (810-818)
the `*` of the `m_width` and `m_depth` lines is one column further right than it would be with one space, and the
`m_height` line's isn't, as `m_height` is two letters longer: the original lined the `*`s up. aud13 landed the spaces
(byte-neutral) and the second `Translate`'s third argument on a line of its own (818):

```cpp
    pos.x = (-m_box->m_width  * 0.5f) + x;
    pos.y = (-m_box->m_depth  * 0.5f) + y;
    pos.z = (-m_box->m_height * 0.5f) + z - bbMin.z;
```

So a one-column offset that shows only on the sibling lines with the shorter member names is alignment spacing, not a
token.
