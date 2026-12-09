# VC6 inlines a one-caller static the original calls: it sat deeper in Android's call tree

Folded into docs/decompiling.md#vc6s-inliner on 2026-11-15.

Family: calls

**Symptom:** a RenderWare static with one caller (offered by VC6 whatever its size) is expanded into its caller, where
the SDK object keeps a copy and calls it, and nothing in the static's own text is big enough to stop it (rtbmp.c's
BMPWriteRow, 342 nodes, into RtBMPImageWrite: #457 kept it external).

**Try:** Android's call tree. A callee's own calls only get the budget left after its size divided by the calls left
(docs/decompiling.md#vc6s-inliner), so each level between the caller and the static takes its share first. RtBMPImageWrite
-> BMPEncode -> BMPWriteFileHeader, BMPWriteInfoHeader, BMPWriteBits -> BMPWriteRow, all static as Android has them,
left BMPWriteRow a budget of 355; with the rest of Android's statements in those four (`return 0;` in the header writers,
the dead `nbyte` locals the DWARF lists) it's 337, below 342, and the call stays, as in rtbmp.obj (whose only copies are
RtBMPImageWrite and BMPWriteRow). A logging compile (`logging-cl.py --vc6 ... /d2Fg<log>`) prints each level's budget.
