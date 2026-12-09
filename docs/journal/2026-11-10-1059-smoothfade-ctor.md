# 2026-11-10: CAESmoothFadeThread's constructor and destructor

**Done:** CAESmoothFadeThread's constructor (4ee9a0) and destructor (4ee9e0) match, from Android's AESmoothFadeThread.cpp. PC's constructor sets the thread handle to INVALID_HANDLE_VALUE and the thread id (unk_4) to 0 first, in its initialiser list, where Android sets m_Thread to NULL in the body: only that order gives the stores' order.

