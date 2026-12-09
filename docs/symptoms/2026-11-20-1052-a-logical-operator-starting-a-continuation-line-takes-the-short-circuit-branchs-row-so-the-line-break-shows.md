# A logical operator starting a continuation line takes the short-circuit branch's row, so the line break shows

Family: order

**Symptom:** a condition joined by `||` or `&&` has rows on two lines in libGTASA, and the short-circuit test (a
`cmpne`/`beq` pair or similar) sits on the second line at a column that holds no operand.

**Try:** read that row as the operator at the start of a continuation line. Its column gives the indentation of the
line break, and the compare's column on the same line places the rest of that line. `CGroupEventHandler::
ComputeFleePedResponse` (5fa130, epi4 #3576): the `cmpne r1, #0x0; beq` is at 2957:2, and the `> 64.0f` compare's
constant load is at 2957:88. So the original had the test on two lines, the second starting with the `||` at column 2
after one tab. With that line, the `>` falls exactly on column 88:

```
	|| (pThreatPed->GetPosition() - membership.GetLeader()->GetPosition()).MagnitudeSqr() > 64.0f)
```

How the first line was spelled isn't known. Where the operator goes doesn't change cl's bytes, so our text keeps
clang-format's layout with `||` at the end of the line. The same layout, with the compares at the continuation line's
column and each `&&`'s own column, was seen in CAutomobile::ProcessControl's static-frames test
([11-14-1327](2026-11-14-1327-the-static-frames-test-brackets-each-magnitudesqr-call.md)).
