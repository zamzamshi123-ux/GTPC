# 2026-12-04: sound, movies and input on the Mac (#4663)

**Done.** Checked on the user's Mac with the Metal build: OpenAL Soft on CoreAudio with EAX on EFX (a wave render
through the front end and the intro: 75 s of sound, -22 to -35 dBFS RMS), FFmpeg's movies drawn by Metal with their
sound, keys through the test pad into a new game, the virtual game controller enumerated as PC's PS2-layout pad. No
macOS change was needed. Written up in docs/macos-port.md.

**Learned.** The Mac's screen was locked during the runs: Metal still drew and presented, but `screencapture` and
window listings see only loginwindow, so the mouse, typing, a real controller and the Finder-start folder chooser's
panel need someone at the Mac (#4666). The front end didn't take the virtual pad's cross as Return in one try.

**Next.** #4673 and #4664.
