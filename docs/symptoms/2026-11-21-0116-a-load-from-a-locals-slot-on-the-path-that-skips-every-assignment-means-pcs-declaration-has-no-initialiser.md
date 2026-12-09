# A load from a local's slot on the path that skips every assignment means PC's declaration has no initialiser

Family: locals

**Symptom:** libGTASA's DWARF gives a local an initialiser's value (a `const_value 0`, or an `=0` range from the
start) and Android's text has `T x = 0;`, but with the initialiser cl gives other code, and ours, declared bare,
matches.

**Try:** find the path that reaches the local's use without passing any assignment, and look at what PC does there.
A copy from the local's stack slot is the uninitialised read: nothing stored there, so PC's text has no initialiser,
whatever the mobile build's DWARF says, and the declaration gets a class RV note. `CPedGeometryAnalyser::
ComputePedHitSide` (5f1e70, PedGeometryAnalyser.cpp; lds5 #3637): libGTASA's `iDir` is const 0 (Android's
`int iDir = 0;`), and when the first dot-product test fails PC copies its slot (`mov ecx, [esp+44h]` at 5f1ef5), as
no store to it came first. `= 0` gives other code under cl. It stays bare, with the note:

```cpp
    float fBestDot = -1.0f;
    // Class RV (#3296, 2026-11-20): libGTASA's iDir is const_value 0 (Android's `int iDir = 0;`), but PC's code has no
    // initialiser: when the first test fails it copies iDir's uninitialised stack slot (mov ecx,[esp+44h] at 5f1ef5),
    // and `= 0` gives other code under cl. PC's revision declares it bare.
    int iDir;
```

This is the exception to reading an initialiser off the location list
([11-20-1524](2026-11-20-1524-an-equals-k-entry-at-a-locals-start-tells-t-r-equals-k-from-a-default-arms-r-equals-k.md)):
when PC's own code reads the slot unset, PC's revision differs there.
