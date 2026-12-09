# 2026-11-09: CPad::Update matches (#38)

**Done:** `CPad::Update` (541c40) was a draft compiled outside `#ifdef` (UpdatePads inlines it), whose comment said its two
temporaries for what Reconcile returns took a slot each where the original shares one. As it stands it compares byte for
byte, and the full build matches with it linked, so it's accepted and the comment is gone.

**Left:** the rest of #38, as before.
