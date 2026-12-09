# 2026-11-18: MainWndProc's WM_CLOSE return by case order, not a goto (#2660)

**Done:** removed the FAKEMATCH (#2660) `goto Return0` in `MainWndProc` (747eb0, src/Game/win/osw.cpp). The function
now ends its switch with WM_DESTROY/WM_CLOSE (plain `return 0;`), WM_KILLFOCUS and WM_SETFOCUS, and matches. All four
gates pass (build `matches`, `try-func.py --all` 0 failed, `--nonmatching` builds, `report.py --summary` unchanged).

**Learned:** variants tried, with the original's `return 0` copy at 748048:
- the plain `return 0;` in place: 2 bytes (the empty case's `je` and 0x20a's table entry go to WM_LBUTTONUP's copy);
- the empty case moved right after WM_CLOSE, or right before WM_DESTROY: 2 bytes, the same;
- WM_CLOSE falling into the empty case: 2 bytes, the same;
- WM_ACTIVATEAPP moved to the top: 2 bytes, and its body stays where it was;
- `default:` returning DefWindowProcA, each `break` case returning it too, WM_CLOSE (or every case) breaking to a final
  `return 0;`: 0x755 and 0x765 bytes against 0x710 (DefWindowProcA calls of their own, as the 2026-11-15 note found);
- WM_DESTROY/WM_CLOSE and the empty case at the end of the switch, either order: 42 bytes. The merge is now right, but
  WM_CLOSE's body is laid out after WM_KILLFOCUS and WM_SETFOCUS, still among the first jump table's cases;
- WM_SIZE through WM_SETFOCUS all at the end: matches;
- WM_DESTROY/WM_CLOSE, WM_KILLFOCUS, WM_SETFOCUS at the end: matches. This one is kept, since it moves the fewest cases.
See docs/symptoms/2026-11-18-2116-*.

**Decided:** a case order is ordinary source, so the tag goes and only a note remains. Nothing shows what the original
order was beyond these bytes. MainWndProc is PC-only, and neither Android nor Steam has a copy.
