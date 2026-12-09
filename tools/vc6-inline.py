#!/usr/bin/env python3
"""Replays VC6's inliner (RenderWare's C2.DLL, 13.00.9044) from a logging compiler's log, to see which calls a size
change expands (docs/decompiling.md#vc6s-inliner).

usage: vc6-inline.py LOG                       each function's calls as replayed: size, budget, left, total, verdict
       vc6-inline.py LOG --check               replays with the log's own sizes and compares every number of every
                                               inline, caller and call line with the log's
       vc6-inline.py LOG --set F=N,G=M         replays with those sizes, and marks each verdict that moves
       vc6-inline.py LOG --sdk OBJ             compares the calls each function keeps with the SDK object's
       vc6-inline.py LOG --sdk OBJ --windows all|F,G [--range LO:HI] [--ignore F,G]
                                               for each function's size, the values that give the SDK object's calls in
                                               every function, with the other sizes as they are

       --function F    only F's replay, or only F's calls compared with the SDK object's

The log comes from `logging-cl.py --vc6 ... /d2Fg<log>` (or a source under RenderWare): its "inline", "caller" and
"call" lines. A copy's list of calls is the log's for that copy, as a function pointer passed in can turn an indirect
call of one copy into a direct one; a copy the log doesn't show, one a changed size expands, has the callee's list from
wherever else the log shows it (its own "inline" block or another copy). A size comes from the function's own "inline"
line or any "caller" line. The SDK object is the file's own object out of the SDK's .lib (the same compiler and flags):
its relocations say which calls each function keeps. Later passes can merge calls (cross-jumping) and a recursive
callee keeps a call in its copy, so compare with our own object first: a call that differs there isn't the budget's.

The rules, from C2's own code:

  10740f87  a function's budget is twice its size, but 1000 if that's 1000 or less, and at most 35000; total = its size
  107389ac  its calls, those whose callee came with a body in the IL, in the IL's order (the order of evaluation, a call
            in another's argument first), n of them; for the i-th, from 0, left = n - i
  1075cd39  the arguments must fit the callee's parameters: if not, no "caller" line and nothing charged
  1075cdd1  the verdict: no past maxdepth (#pragma inline_depth, 8); yes for __forceinline (flags68 has 2000h); no once
            total is over 35000; yes if the size is 40 or less, or no more than the budget left
  1075ce23  a later refusal, with nothing charged
  1075ceda  unless __forceinline, the budget loses the size if it's over 40, and total gains it whatever it is
  1075cf8a  the copy's own calls, at once, depth first, one level deeper, with the budget left divided by left
            (1075d06e, truncated); unless the callee is __forceinline, what they used comes off the caller's budget and
            onto its total. A refusal here, or in 1075d196, keeps every charge already made

A size is the front end's count of the nodes in the function's trees, before any optimisation
(docs/symptoms/2026-11-14-1107), measured part by part:

  a void function with no parameters, { }        11, + 1 for each parameter (the return type changes nothing)
  a declaration                                  0, or as an assignment with an initialiser (int l = 1; is 4)
  an expression statement                        1 + the expression
  a { } block inside the function                2
  if (c) s / else s                              2 + c + s / 2 + s
  while (c) s, do s while (c);                   4 + c + s
  for (;;) s / for (i = 0; i < 4; i++) s         3 + s / 18 + s
  switch (e) { }                                 8 + e; case k: 3, another label on the same statement 2, default: 1
  break; continue; goto L; L:                    1 each
  return; / return e;                            1 / 2 + e
  a constant, or what folds to one (NULL, -1)    1
  a variable read / written, or &x               2 / 1
  a = b                                          1 + a + b
  a += k, a |= k / a++, ++a                      1 + a + k / 1 + a + 1
  a binary operator, a comparison, - or ~        1 + the operands
  && / || in a condition                         1 / 2 + the operands
  !x in a condition / as a value                 x / 1 + x
  c ? a : b / (a, b)                             2 + c + a + b / 1 + a + b
  an explicit cast, even one that makes no code  1 + the operand
  an implicit conversion                         0
  *p read / written                              p + 1 / p
  s.m / p->m read (written: one fewer)           4 / 5
  a[2] / a[i] read, a an array (written: 1 less) 4 / 7
  f(x, ...) / fp(x, ...) through a pointer       3 / 4, + 1 + each argument
  brackets round a float or double, each pair    1
  brackets round an integer or a pointer         0

So a bare test (if (p), if (!p)) is 0 and p != NULL is 2 more, and RWRETURN's return (x); is one more than return x;
for a float only. A callee of 175 or more never gets a "caller" line unless it's inline or a static with one caller.
"""
import argparse
import collections
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import coff

INLINE = re.compile(r"inline (\S+) size=(\d+) budget=(-?\d+)$")
CALLER = re.compile(r"caller (\S+) callee (\S+) go=(\d) size=(\d+) budget=(-?\d+) depth=(\d+) maxdepth=(\d+) "
                    r"left=(\d+) total=(\d+) flags68=([0-9a-f]+)$")
CALL = re.compile(r"call (\S+) inlined=(\d) budget=(-?\d+) total=(\d+)$")
PREFIX = "C2LOG:\t"
SMALL = 40                  # a callee this size or less is never charged to the budget
TOTAL_LIMIT = 35000         # past it nothing more is expanded, and no budget is more
BUDGET_MIN = 1000
FORCEINLINE = 0x2000        # in flags68
MAXDEPTH = 8
OFFERED = 175               # the front end leaves out the body of a callee this size or more, unless inline or a static
REL32 = 0x14                # IMAGE_REL_I386_REL32, a call's
# what became of a call that was let through, read from its "call" line: nothing charged, charged, its copy's calls
# walked too, or expanded
BEFORE_CHARGE, AFTER_CHARGE, AFTER_WALK = "refused", "refused after the charge", "refused after its calls"


class Function:
    """One "inline" block of the log: a function, its size and budget, and its calls as the log shows them."""

    def __init__(self, name, size, budget):
        self.name, self.size, self.budget, self.calls = name, size, budget, []


def parse(path):
    """The log's inline blocks, in order, each with its calls as a tree of dicts: a call with a verdict has the "caller"
    line's numbers, and "kids", the calls in its copy; every call has its "call" line's (inlined, after,
    total_after)."""
    blocks = []
    stack = pending = None
    with open(path, errors="replace") as f:
        for line in f:
            if not line.startswith(PREFIX):
                continue
            line = line[len(PREFIX):].rstrip("\n")
            m = INLINE.match(line)
            if m:
                blocks.append(Function(m.group(1), int(m.group(2)), int(m.group(3))))
                stack, pending = [blocks[-1].calls], []
                continue
            if stack is None:
                continue
            m = CALLER.match(line)
            if m:
                call = {"callee": m.group(2), "verdict": True, "go": int(m.group(3)), "size": int(m.group(4)),
                        "budget": int(m.group(5)), "depth": int(m.group(6)), "maxdepth": int(m.group(7)),
                        "left": int(m.group(8)), "total": int(m.group(9)), "flags": int(m.group(10), 16), "kids": []}
                stack[-1].append(call)
                stack.append(call["kids"])
                pending.append(call)
                continue
            m = CALL.match(line)
            if m:
                if pending and pending[-1]["callee"] == m.group(1) and stack[-1] is pending[-1]["kids"]:
                    call = pending.pop()
                    stack.pop()
                else:   # turned down before its verdict: there's no "caller" line
                    call = {"callee": m.group(1), "verdict": False, "kids": []}
                    stack[-1].append(call)
                call.update(inlined=int(m.group(2)), after=int(m.group(3)), total_after=int(m.group(4)))
    for block in blocks:
        classify(block.calls)
    return blocks


def classify(calls):
    """Says of each call let through (go=1) and not expanded where it was refused, from its lines."""
    for call in calls:
        classify(call["kids"])
        if not call["verdict"] or not call["go"]:
            continue
        if call["inlined"]:
            call["veto"] = None
        elif call["kids"]:
            call["veto"] = AFTER_WALK
        elif call["total_after"] == call["total"]:
            call["veto"] = BEFORE_CHARGE
        else:
            call["veto"] = AFTER_CHARGE


class Log:
    """What a replay needs from a log: each function's size, whether it's __forceinline, and its list of calls."""

    def __init__(self, path):
        self.blocks = parse(path)
        self.functions = {}             # name -> its last inline block
        self.sizes, self.force, self.lists = {}, {}, {}
        for block in self.blocks:
            self.functions[block.name] = block
            self.sizes[block.name] = block.size
        for block in self.blocks:
            if block.calls:
                self.lists.setdefault(block.name, listed(block.calls))
            self.visit(block.calls)

    def visit(self, calls):
        for call in calls:
            if call["verdict"]:
                self.sizes.setdefault(call["callee"], call["size"])
                self.force[call["callee"]] = bool(call["flags"] & FORCEINLINE)
                if call["go"] and call["kids"]:
                    self.lists.setdefault(call["callee"], listed(call["kids"]))
            self.visit(call["kids"])

    def callees(self, name, seen=None):
        """Every function name's copies can call, however deep."""
        seen = set() if seen is None else seen
        for callee, _ in self.lists.get(name, []):
            if callee not in seen:
                seen.add(callee)
                self.callees(callee, seen)
        return seen


class Replay:
    """C2's walk (107388f3) over a function's calls, with the given sizes. With check, every number is compared with
    the log's lines where they're the same call."""

    def __init__(self, log, sizes=None, check=False):
        self.log, self.sizes, self.check = log, sizes or log.sizes, check
        self.differences, self.compared = [], collections.Counter()

    def differ(self, where, what, logged, replayed):
        self.compared[what] += 1
        if logged != replayed:
            self.differences.append((where, what, logged, replayed))

    def run(self, name, block=None):
        """Replays name, against block (one of its inline blocks) if given: returns the calls it keeps, by callee, and
        the events, one for each call looked at."""
        size = self.sizes[name]
        budget = BUDGET_MIN if 2 * size <= BUDGET_MIN else min(2 * size, TOTAL_LIMIT)
        if self.check and block is not None:
            self.differ(name, "inline budget", block.budget, budget)
        state = {"total": size}
        kept, events = collections.Counter(), []
        if block is None and name in self.log.functions:
            block = self.log.functions[name]
        logged = block.calls if block is not None else None
        calls = listed(logged) if logged is not None else self.log.lists.get(name, [])
        self.walk(calls, logged, budget, 1, state, kept, events, name)
        return kept, events

    def walk(self, calls, logged, budget, depth, state, kept, events, where):
        start = budget
        for i, (callee, verdict) in enumerate(calls):
            left = len(calls) - i
            entry = logged[i] if logged is not None and i < len(logged) else None
            if entry is not None and entry["callee"] != callee:
                entry = None
            here = f"{where} > {callee}"
            event = {"depth": depth, "callee": callee, "budget": budget, "left": left, "total": state["total"],
                     "logged": entry}
            events.append(event)
            if not verdict:
                kept[callee] += 1
                event["verdict"] = "no verdict"
                if self.check and entry is not None:
                    self.differ(here, "call budget", entry["after"], budget)
                    self.differ(here, "call total", entry["total_after"], state["total"])
                event.update(after=budget, total_after=state["total"])
                continue
            size, force = self.sizes[callee], self.log.force.get(callee, False)
            maxdepth = entry["maxdepth"] if entry is not None else MAXDEPTH
            event.update(size=size, force=force)
            if depth > maxdepth:
                go, why = False, "past maxdepth"
            elif force:
                go, why = True, None
            elif state["total"] > TOTAL_LIMIT:
                go, why = False, "total over 35000"
            else:
                go = size <= SMALL or size <= budget
                why = None if go else "over the budget"
            if self.check and entry is not None:
                for what, value in (("budget", budget), ("left", left), ("total", state["total"]), ("depth", depth),
                                    ("go", int(go))):
                    self.differ(here, "caller " + what, entry[what], value)
            veto = entry.get("veto") if entry is not None and go and entry["go"] else None
            if not go or veto == BEFORE_CHARGE:
                kept[callee] += 1
                event["verdict"] = why or veto
            else:
                if not force:
                    if size > SMALL:
                        budget -= size
                    state["total"] += size
                if veto == AFTER_CHARGE:
                    kept[callee] += 1
                    event["verdict"] = veto
                else:
                    # a copy's calls are the log's where it shows this copy's: a function pointer passed in can make
                    # one copy's indirect call a direct one
                    shown = entry is not None and entry["go"] and (entry["inlined"] or entry["kids"])
                    copy = listed(entry["kids"]) if shown else self.log.lists.get(callee, [])
                    used = self.walk(copy, entry["kids"] if entry is not None else None, budget // left, depth + 1,
                                     state, kept, events, here)
                    if not force:
                        budget -= used
                        state["total"] += used
                    if veto == AFTER_WALK:
                        kept[callee] += 1
                    event["verdict"] = veto or "expanded"
            event.update(after=budget, total_after=state["total"])
            if self.check and entry is not None:
                self.differ(here, "call budget", entry["after"], budget)
                self.differ(here, "call total", entry["total_after"], state["total"])
        return start - budget


def listed(calls):
    """A list of calls as the log shows it, for a replay: (callee, whether it had a verdict)."""
    return [(c["callee"], c["verdict"]) for c in calls]


def count(calls, counter):
    """How many caller and call lines a tree of calls has."""
    for call in calls:
        counter["caller"] += call["verdict"]
        counter["call"] += 1
        count(call["kids"], counter)


def logged_verdict(entry):
    if not entry["verdict"]:
        return "no verdict"
    return "expanded" if entry["inlined"] else "called"


def show(log, name, sizes):
    """Prints a function's replay, a line for each call looked at, marking a verdict that isn't the log's."""
    kept, events = Replay(log, sizes).run(name)
    size = sizes[name]
    print(f"{name} size={size} budget={BUDGET_MIN if 2 * size <= BUDGET_MIN else min(2 * size, TOTAL_LIMIT)}")
    for e in events:
        line = "  " * e["depth"] + e["callee"]
        if "size" in e:
            line += f" size={e['size']}" + (" forceinline" if e["force"] else "")
        line += f" budget={e['budget']} left={e['left']} total={e['total']} -> {e['verdict']}"
        line += f", budget={e['after']} total={e['total_after']}"
        entry = e["logged"]
        replayed = e["verdict"] if e["verdict"] in ("expanded", "no verdict") else "called"
        if sizes is not log.sizes and entry is not None and logged_verdict(entry) != replayed:
            line += f" (the log: {logged_verdict(entry)})"
        elif sizes is not log.sizes and entry is None:
            line += " (not in the log)"
        print(line)


def bare(name):
    """A C symbol's name as the log has it, without its _"""
    return name[1:] if name.startswith("_") else name


def object_calls(path):
    """The calls each function of an object makes, by callee, from its REL32 relocations."""
    obj = coff.Object(path)
    found = {}
    for number, section in enumerate(obj.sections, 1):
        if not section["flags"] & coff.EXECUTE:
            continue
        starts = sorted((s["value"], bare(s["name"])) for s in obj.symbols.values()
                        if s["section"] == number and s["type"] & coff.FUNCTION_TYPE)
        for _, name in starts:
            found.setdefault(name, collections.Counter())
        for offset, index, kind in section["relocations"]:
            owner = [name for start, name in starts if start <= offset]
            if kind == REL32 and owner:
                found[owner[-1]][bare(obj.symbols[index]["name"])] += 1
    return found


def mismatches(log, sizes, sdk, functions):
    """(function, callee, kept by the replay, kept by the SDK object) for each callee whose count differs."""
    replay = Replay(log, sizes)
    found = []
    for name in functions:
        kept, _ = replay.run(name)
        for callee in sorted(log.callees(name)):
            if kept.get(callee, 0) != sdk[name].get(callee, 0):
                found.append((name, callee, kept.get(callee, 0), sdk[name].get(callee, 0)))
    return found


def windows(log, sdk, functions, targets, low, high):
    """For each target, the sizes, the others unchanged, at which the replay keeps the SDK object's calls."""
    for name in targets:
        if name not in log.sizes:
            print(f"{name}: no size in the log")
            continue
        good = [log.sizes[name] + d for d in range(low, high + 1) if log.sizes[name] + d > 0
                and not mismatches(log, dict(log.sizes, **{name: log.sizes[name] + d}), sdk, functions)]
        ranges = []
        for value in good:
            if ranges and value == ranges[-1][1] + 1:
                ranges[-1][1] = value
            else:
                ranges.append([value, value])
        print(f"{name:45} {log.sizes[name]:5}  " + (" ".join(f"{a}-{b}" for a, b in ranges) or "-"))


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("log")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--function")
    parser.add_argument("--set", help="F=N,G=M: replay with these sizes")
    parser.add_argument("--sdk", help="the file's object out of the SDK's .lib")
    parser.add_argument("--windows", help="all, or F,G: the sizes that give the SDK object's calls (with --sdk)")
    parser.add_argument("--range", default="-100:100", help="LO:HI, the changes --windows tries")
    parser.add_argument("--ignore", default="", help="F,G: functions --sdk leaves out")
    args = parser.parse_args()
    log = Log(args.log)
    if args.function and args.function not in log.sizes:
        sys.exit(f"{args.function} isn't in {args.log}")

    if args.check:
        replay = Replay(log, check=True)
        blocks = [b for b in log.blocks if not args.function or b.name == args.function]
        for block in blocks:
            replay.run(block.name, block)
        lines = collections.Counter()
        for block in blocks:
            lines["inline"] += 1
            count(block.calls, lines)
        compared = {"inline": replay.compared["inline budget"], "caller": replay.compared["caller go"],
                    "call": replay.compared["call total"]}
        print(", ".join(f"{compared[k]} of {lines[k]} {k} lines" for k in ("inline", "caller", "call")) +
              f" compared, {sum(replay.compared.values())} numbers: {len(replay.differences)} differences from the log")
        for where, what, logged, replayed in replay.differences:
            print(f"  {where}: {what} {logged} in the log, {replayed} replayed")
        return 1 if replay.differences else 0

    sizes = dict(log.sizes)
    for item in (args.set or "").split(",") if args.set else []:
        name, value = item.split("=")
        if name not in sizes:
            sys.exit(f"{name} isn't in {args.log}")
        if (sizes[name] < OFFERED) != (int(value) < OFFERED):
            print(f"warning: {name} at {value} crosses {OFFERED}, which changes whether it's offered at all, and "
                  f"the log can't say how")
        sizes[name] = int(value)

    if not args.sdk:
        names = [args.function] if args.function else [b.name for b in log.functions.values() if b.calls]
        for name in names:
            show(log, name, sizes if args.set else log.sizes)
        return 0

    sdk = object_calls(args.sdk)
    ignored = set(args.ignore.split(","))
    functions = [n for n, b in log.functions.items() if b.calls and n in sdk and n not in ignored]
    if args.function:
        functions = [args.function]
    if not args.windows:
        found = mismatches(log, sizes, sdk, functions)
        print(f"{len(functions)} functions compared with {os.path.basename(args.sdk)}: {len(found)} calls differ")
        for name, callee, ours, theirs in found:
            print(f"  {name}: {callee} called {ours} times in the replay, {theirs} in the SDK object")
        return 1 if found else 0
    if args.set:
        sys.exit("--windows starts from the log's sizes: leave out --set")
    low, high = map(int, args.range.split(":"))
    base = mismatches(log, log.sizes, sdk, functions)
    print(f"with the log's sizes {len(base)} calls differ from the SDK object's"
          + "".join(f"\n  {name}: {callee} called {ours} times in the replay, {theirs} in the SDK object"
                    for name, callee, ours, theirs in base))
    windows(log, sdk, functions, sorted(log.sizes) if args.windows == "all" else args.windows.split(","), low, high)
    return 0


if __name__ == "__main__":
    sys.exit(main())
