# 2026-12-03: two parallel test runs could share one Xvfb (x64a, #4421)

**Found** while auditing the x86-64 port (#4421): two `roundtrip` runs started together both ended up on :200. The
second one's Xvfb logged "Server is already active for display 200" and was exiting, but `start_xvfb`
(`tools/playtest.py`, used by side-by-side.py, and `port/linux/tools/xvfb-check.py`) looked only at whether the
socket existed (it did: the other run's) and whether its own Xvfb was still alive after a fixed 0.5 s. Under load
the losing Xvfb is still alive at that point, so both games drew on one display. The one without focus then stopped
before the game started (PC pauses when it's not the foreground window), and its run timed out.

**Fix:** `owns_display` checks the lock file `/tmp/.X<n>-lock` for our Xvfb's pid. If another pid is there, ours is
ended and the next number is tried. The display rules (:200 and up, explicit numbers, never another run's files) are
unchanged.

**Measured:** six `start_xvfb` calls started at once, three rounds. With origin/main's playtest.py the 18 runs landed
on four displays (:201 eight times, :203 five times...). With the fix each round got :201-:206, one run each. The
xvfb-check.py copy has the same change. Four at once got four displays there too.
