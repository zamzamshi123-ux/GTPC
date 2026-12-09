# 2026-12-04: (num3) the sprites' quad corners explained (#4452)

Sprite.cpp has 161 constant subscripts, the most of any file in the inventory: every one is a quad's corner, x, y,
u, v and the vertices [0] to [3].

## Done

- One comment above the first sprite function says which corner each subscript is (top left, then down, along and up)
  and how the buffered sprites' 6 indices make the two triangles (CSprite2d::AddTrilistIndices).

## Decided

- The subscripts stay as they are: a name per corner would be longer than the code it names. Comment only. Same
  bytes.
