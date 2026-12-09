# A float getter's return bracket is a header form that turns its callers' x87 code round

Family: floats

**Symptom:** Android's text calls an inline float getter (`Distance / GetRollOffFactor()`, `GetEmittedVolume() + ...`),
libGTASA inlines it on that line, and cl 13 compiles it differently from the original: the getter's load moves ahead of
an `fsqrt`, or the frame grows by 4 (CAESound::CalculateVolume, 4efa10: 73 and 84 bytes off). Reading the member
directly or splitting the statement through a local gets the bytes back, but those are invented forms (#2713, #2814).
`const` on the getter changes nothing (still 73/84 off).

**Try:** bracket the getter's return in the header, `float GetRollOffFactor() { return (m_RollOffFactor); }`: the
bracket is a paren node in every inlined copy (crL R1), and with it Android's own text matches (crY, 2026-11-22: both
getters bracketed, CalculateVolume as Android's 451-452 have it, libGTASA's rows 742-743; whole unit and build match).
It is the same header form #2068 gave AESoundManager.h's GetDistanceFromCamera, GetDistanceFromCameraLastFrame and
GetDoppler, and #2242 GetRelativeFrequency, GetRelativePlaybackFrequency and GetListenerVolume, so PC's header looks
bracketed throughout. Nothing in libGTASA backs the bracket: r15c puts an inlined getter's load at the member's
column, so `return (x)` would move it one on, but libGTASA's header text isn't known (its getters' columns run from
29 to 49), so the rows can't tell the forms apart. That is class UB (a bracket the columns can't see, #3296's
2026-11-20 ruling): it takes a plain note saying so, as AESoundManager.h's has (aud23). When a tag
replaces a float getter by its member or a local copy, try the bracketed getter before anything else; it costs no
symbol, so no count window moves, but every other inlined copy of the getter must still match (try-func --all).

Only for float getters: under cl 13 a bracket round an integer or a pointer leaves no node
([11-21-0004](2026-11-21-0004-a-redundant-float-bracket-is-one-paren-node-plus-one-on-every-later-tv-and-four-other-forms-give-the-same.md),
crL), so an int or enum getter's bracket can't change its callers. That leaves out #2814's TaskAttack site, whose
getter is GetWeaponState, an enum. #1162's is GetMatrix(), which returns a reference, and crY didn't try it.

aud23's column test (`~/.cache/gtasa-pc/fm/aud23/paren`, two small r15c compiles): in `float GetB() { return (m_B);
}` the inlined load's row is at `m_B`'s column, one past the bracket, and in `V *GetP() { return &m_P; }` at `m_P`'s,
one past the `&`. So the row follows the member's name, whatever is written before it; `return(x)`, with no space,
puts the member where `return x` has it, so only a known header text tells a bracket from a space.
