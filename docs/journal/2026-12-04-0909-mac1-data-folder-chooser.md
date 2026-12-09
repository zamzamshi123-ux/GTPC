# 2026-12-04: the Mac's data folder chosen at first start (#4673)

**Done.** A `.app` started from the Finder starts in `/` with no arguments. When neither the remembered folder nor the
`.app`'s own folder is the game's, `platform/data_folder_macos.mm` shows AppKit's folder chooser (before SDL starts,
making NSApp itself) until the player picks a folder with `models/gta3.img` and `data/gta.dat` or cancels; paths.cpp
then remembers it as before. Only a start in `/` asks: Terminal starts elsewhere and CI keep the message and exit 1.
`$GTASA_PORT_DATA_CHOOSE` stands for the pick in tests, `$GTASA_PORT_NO_MESSAGE_BOX` shows none. `start-check.sh`
covers both from `/`.

On the user's Mac: the test pick sets `data-folder` and the next start from `/` finds the game with no question; an
`open` start waits on the panel (the screen was locked, so it couldn't be seen or clicked: #4666).
