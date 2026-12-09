// Forced ahead of every unit of RWMBR's renderer (port/linux/renderer) in the clang-built Windows exe
// (tools/modernrender.py, #4688): what those units take from a POSIX C library that VC7's, the exe's C runtime, has
// under other names or not at all. Nothing of the game's sees it.
#pragma once

// clang's own <stdint.h> (VC7 has none): EGL's and Khronos' headers ask for intptr_t and the fixed-width types
#include <stdint.h>
#include <stdarg.h>
#include <stdio.h>
#include <string.h>

#ifdef __cplusplus
extern "C" {
#endif

// C99's snprintf and vsnprintf: VC7 has _vsnprintf, which leaves the string unterminated when it doesn't fit and
// returns -1 then; these always terminate it and return the length the whole text would have had
static __inline int port_vsnprintf(char *buffer, size_t size, const char *format, va_list args)
{
    int length;
    // VC7's va_list is a pointer into the arguments (no va_copy): read twice from the same place
    va_list copy = args;
    length = _vscprintf(format, copy);
    if (size)
    {
        int written = _vsnprintf(buffer, size, format, args);
        if (written < 0 || (size_t)written >= size)
            buffer[size - 1] = '\0';
    }
    return length;
}

static __inline int port_snprintf(char *buffer, size_t size, const char *format, ...)
{
    int length;
    va_list args;
    va_start(args, format);
    length = port_vsnprintf(buffer, size, format, args);
    va_end(args);
    return length;
}

#define snprintf port_snprintf
#define vsnprintf port_vsnprintf
#define strcasecmp _stricmp
#define strncasecmp _strnicmp

#ifdef __cplusplus
}
#endif
