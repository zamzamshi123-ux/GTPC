# A case arm written twice adds frame references that the cross-jumper later removes

Family: locals

**Symptom:** a draft's frame has two variables swapped between slots of the same sort key (references * 1000 / size
tied), and `frame-model.py whatif` says one more reference to one of them gives the original's order, but the
original's code references that variable exactly as often as ours: "a reference cl drops".

**Try:** cl 13 packs the frame before the cross-jumper merges identical tails, so a reference in a block that's later
merged into another still counts. A switch arm whose body is the same as another arm's (`fXBlend = 1.0f; fZBlend =
0.0f; break;` for two groups of case labels) compiles to one copy of the code, but the frame sees both copies'
references. In CTaskUtilityLineUpPedWithCar::ProcessPed (6513a0) splitting the PULLOUT and CLOSE_OUTSIDE labels into two
arms with the same body took fXBlend from 12 to 13 references (key 3000 -> 3250) and put it below vecOffset, as in the
original (143 -> 101 in the `try-func --diff` sequence count). Which arm comes first in the source decides which copy
survives and where its block is laid out, so try both orders. The arms are invented unless something backs them.
