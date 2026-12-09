# A loop-top row repeated at each pass is a `while` on a flag set first, not a do-while

Family: loops

**Symptom:** a flag-driven retry loop is a do-while in our text (`do { flag = false; ... } while (flag);`), and cl 13
gives the same bytes for it and for `flag = true; while (flag) { ... }`, so only the rows can tell them apart. In
libGTASA the test's row sits on the loop's top line and comes again at each pass: CMessages::ClearThisPrint (69ea30)
row 1190:2 and ClearThisBigPrint (69ebe0) row 1280:2. A do-while's test row is on its last line, the `while (...)`
after the closing brace.

**Try:** the `while` on a flag set just ahead of it. dwt3 (#3530) landed both, same bytes, and ClearThisBigPrint's
DWARF flags `bAStringHasBeenCleared` and `bStringsMatch` are const 1, as the `while` form gives:

```diff
-    do
+    bAStringHasBeenCleared = true;
+
+    while (bAStringHasBeenCleared)
     {
         bAStringHasBeenCleared = false;
         bStringsMatch = false;
...
-    } while (bAStringHasBeenCleared);
+    }
```

The same pass took two more orders from libGTASA: the DWARF's declaration lines put the `Int16` line before the
`Bool8` one (1273/1274, 1183/1184), and rows 1298:21 and 1206:22 are the shorter name's `++`, so `HandyBIGPointer++`
and `HandyBriefPointer++` come before `HandyTextToClearPointer++`. Rows that tell a `for` from a `while` are in
[11-14-0240](2026-11-14-0240-a-loops-header-rows-tell-a-for-from-a-while.md).
