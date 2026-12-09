# FAKEMATCH cleanup, game code (fmd, bottom of fmB.tsv)

Worked fmB.tsv from the bottom (454) up, then (once fmb had finished) through the rest it hadn't tried. Cheap check first (Android's form on
current main), then ~20 minutes on the close ones.

Closed: #491 (RecvBytes: an error returns `received`, a closed connection breaks), #537 (Kitchen_FurnishEdges: Android's
form matches now), #589 (CAEAudioUtility::GetRandomNumberInRange calls CGeneral's, as Android), #629 (a found flag in place
of the goto; symptom file), #647 (BreakObject_c::Init: `GetMatrix()` matches now; #537 and #647 landed identically in #1994), #664 (index set just
before the loop), #777 (FxRandomRange as a macro with the random fraction bracketed, and `MAX(1, (int32)(...))` for the
particle counts).
Partial: #454 (IntersectRay takes Android's DotProduct since #1988 bracketed its sum; the two PedGeometryAnalyser sites
are still 4 bytes off), #619 (FillZonesWithGangColours matches as Android writes it, with its ten-gang loop and the filter; CreateZone's
unsigned compares remain).

Leads left on the issues: #524 matches with `else if (m_status < 50)`; #583's RegisterOne matches with one `Length` reused for both
normalisations. Each was left open because it swaps one workaround for another.
