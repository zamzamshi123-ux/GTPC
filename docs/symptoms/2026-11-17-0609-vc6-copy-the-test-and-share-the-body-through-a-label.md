# VC6: copy only the test and share the body through a label, so the copies merge after colouring

Family: locals

**Symptom:** under VC6, a value needs two or three more references in call-free blocks to keep its register through a
stretch (a probe such as a volatile read gives the right registers plus its own load). Writing a case or arm out again
with the same body adds the references but VC6 keeps the copies. Each copy's print or call loads its function pointer
(RwEngineInstance) into the next round-robin scratch register, so the copies aren't identical after colouring and the
merge pass leaves them.

**Try:** copy only the call-free test, and send every copy to one shared body through a label. In
`_rpD3D9GenerateVertexShader` (75f0b0) the texcoord0 case group became three arms:
`case BUMPMAP: if (desc->numTexCoords <= 0) break; goto texcoord0;`, the same for ENVMAP, and the rest of the group
with `if (desc->numTexCoords > 0) { texcoord0: print; } break;`. VC6 colours with the two extra test blocks (desc's
piece from the prelit test to the switch goes from weight -2 to 2 and keeps eax), then merges the identical tests into
the exe's single one. The function matches (FAKEMATCH #3010), where two tagged volatile reads had left 2 instructions.
The test's spelling matters: `if (n > 0) goto texcoord0; break;` comes out as `test; ja; jmp` and one copy stays
(3 instructions). One extra arm isn't enough (370 off), and two are.
