# ML 7's .model flat gives an object an empty .text and .data aligned to 16, and LINK aligns the next object's data to them

Family: tools

**Symptom:** under LINK 7.0, an object's `.data` comes up to 15 bytes late after a member assembled by ML, with zeros
between (cpuext.c's strings at 8e26f0 instead of 8e26e4, after rwcore's x86matvc.obj, x86matml.obj and baprocfp.obj).
ld's build doesn't show it: the script places each section by address.

**Try:** ML 7 writes `.text` and `.data` sections of 0 bytes, aligned to 16, for `.model flat`, though the file only
uses its own segments (`_rwcseg`, `_rwdseg`), and LINK aligns to an empty section like any other. The SDK's objects
(ML 6.15) have only their own segments. Leave out `.model flat` and `assume cs:FLAT, ds:FLAT, es:FLAT, ss:FLAT`
instead: the three objects' segments, relocations and symbols are the same, and the empty sections go (dat, #3736).
