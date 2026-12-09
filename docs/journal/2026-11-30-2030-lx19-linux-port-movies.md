# 2026-11-30: Linux port: the movies through osw.cpp's player on a DirectShow subset over FFmpeg (lx19, #4462)

**Done** (port code only, nothing in `src/`):

- osw.cpp's movie player is in `osw_linux.cpp` as it is: `CreateVideoPlayer`, `videoPlayerShow`, `videoPlayerEvent`,
  `videoPlayerWaitState`, `ReleaseVideoPlayer`, `StopVideoPlayer`, the graph's globals, WinMain's
  `GS_INIT_LOGO_MPEG`/`GS_LOGO_MPEG`/`GS_INIT_INTRO_MPEG`/`GS_INTRO_MPEG`/`GS_INIT_ONCE` cases (one skip test per
  state, as there), MainWndProc's `WM_USER + 13` and `WM_ACTIVATEAPP`'s movie case (pause while away, run on return,
  no movies if the window goes away full screen at start-up). `platform.h`'s `PortMovie*` hooks are gone.
- `include/prerelease/dshow.h`: the DirectShow subset that code calls; `movie/dshow_ffmpeg.cpp` implements it on
  FFmpeg (the system's libavformat, libavcodec, libswscale, libswresample, approved and already in the nix shell). One
  object is the filter graph manager; `PortDirectShowPump`, called by the message loop, does what DirectShow's
  threads do: refills a looping DirectSound buffer on the port's DirectSound (`dsound_openal.cpp` gains
  `DirectSoundCreate8`), takes its play cursor as the clock, draws a due frame in a 32-bit texture raster with an Im2D
  quad over the game's camera and shows it, and at the end queues `EC_COMPLETE` and returns the notify window's
  message for `videoPlayerEvent`.
- The port's one change to PC's code: a movie whose graph couldn't be made is skipped (`!mediaControl` in the skip
  test), where PC waits for a key; the activate case doesn't ask a graph that isn't there.
- `stubs/movie_null.cpp` is now DirectShow with no filter graph (`CoCreateInstance` fails), for the null renderer, the
  headless build and `-DGTASA_PORT_MOVIES=null`. Without OpenAL the movies play on the monotonic clock, silent.
- Small Win32 pieces: `UpdateWindow`, `GetClientRect`, `SetFocus` (osw_linux.cpp), `MultiByteToWideChar` (win32.cpp).
- docs/linux-port.md: a Movies section, the platform table and stubs list, phase 5 done.

**Verified** on Xvfb (llvmpipe), windowed 800x600, the game in a `bwrap` sandbox with its own `/dev` and no udev
database (as lx18's tests), OpenAL Soft's wave writer into the scratchpad:

- both movies play to their end (`movie complete at 15.40 s`, `88.80 s`; the files are 15.37 s and 88.79 s long),
  then `GS_INIT_ONCE` and the main menu; screenshots at 5-125 s show the two logos, the title credits and the menu,
  with the right colours (the orange and blue R*);
- sound: Logo.mpg -30 to -48 dB RMS a second where it has sound, GTAtitles.mpg -42 rising to -15 dB (each movie opens
  its own device, so each wave file holds the last one's);
- skipping: Return during the logo skipped both movies (the key still down when the second starts:
  `NewState.CheckForInput()`, PC's code), a held left click during the titles skipped them, and so did a button of
  lx18's virtual pad (`GTASA_PORT_TEST_PAD`), each to the menu;
- `-DGTASA_PORT_AUDIO=null` (FFmpeg, no OpenAL): the logo ends on the monotonic clock at 15.38 s;
- the null build (`-DGTASA_PORT_AUDIO=null -DGTASA_PORT_RENDERER=null -DGTASA_PORT_WINDOW=headless`): builds,
  3,000 frames pass states 1-4 at once (movies skipped) to the menu, exit 0.

**Left:** nothing for #4462. The movies are stretched to the window as DirectShow's video window is on PC (no
letterbox for wide modes); each movie opens and closes its own OpenAL device, as each graph has its own DirectSound.
