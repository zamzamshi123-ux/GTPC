# A function-level local that libGTASA's DWARF has in one block joins another block's slot group

Family: locals

**Symptom:** a draft's sorted frame is off almost everywhere (293 masked instructions in
`CTaskUtilityLineUpPedWithCar::ProcessPed`, 6513a0, against 74 with the frame masked), and a float declared at
function level is assigned in two blocks that never run together: here fCurrentHeading, in the heading blend
(`fCurrentHeading = pPed->m_fCurrentHeading;`) and in the GETOUT slerp's `matPed.SetRotateZOnly(...)`.

**Try:** compare every local's scope in libGTASA's DWARF (a variable under a `DW_TAG_lexical_block` is that block's)
with the text's. libGTASA has one fCurrentHeading, local to the blend block (TaskCarUtils.cpp:2579, as Android's text
has it), and none in the GETOUT block, so the function-level variable was ours. Declaring it in the blend block gives
157 masked instructions. The original's GETOUT still stores the heading into `this`'s slot group as well as pushing it
(`mov eax, edx; push eax; ...; mov [esp+1Ch], edx`), which only a variable assigned there gives; one of the DWARF's
function-level floats that mobile never uses (fCurrTime, fTimeStep) gives that store and 116, but which one it is
can't be read off anything. A slot list off by whole groups can come from one variable's scope, not only its
references: the scope decides which slot group the variable is packed into.
