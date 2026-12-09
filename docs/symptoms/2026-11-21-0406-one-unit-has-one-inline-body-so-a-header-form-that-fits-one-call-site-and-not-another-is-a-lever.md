# One unit has one inline body, so a header form that fits one call site and not another is a lever

Family: calls

**Symptom:** a function calls the same inline several times, and a lever-set search finds that the real header's body
matches at one call while the tagged helper is still needed at the others. `CWaterLevel::CalculateWavesForCoordinate`
(6e6ef0, #2968): the third wave's cosine matched as `CMaths::CosTabel`, the bracketed body libGTASA's columns show,
while the first and second still need the unbracketed `CosTabelUnbracketed` (lev2 put the third on the real one,
#3656).

**Try:** keep every call site on one body. libGTASA's DWARF inlines `_ZN6CMaths8CosTabelEf` at all three waves
(2591, 2598, 2604), and a unit is compiled against one definition of an inline, so the original can't have had the
bracketed body at one wave and the unbracketed one at the others. The third wave matches with either body
(main matched with the helper at all three before #3656), so its bytes choose nothing; the only one-body reading the
bytes allow is the helper at all three. aud12 put the third wave back on the helper (#3664), with the tag:

```cpp
    CalculatedCos = Mult * SmallWavesMult2 * SmallWavesAmpl * (TWOPI / 20.0f) * CosTabelUnbracketed(ArgToSinus);
```

The mixed state had the same invented helper and the same tag as before, so it wasn't fewer invented parts; it was a
state the original can't have been in. A site that matches with either form is no evidence for the form; count a site
as progress only when the change holds at every site the DWARF names.
