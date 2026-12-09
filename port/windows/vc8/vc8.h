/* What Visual C++ 2005 (VC8, cl 14) hasn't got of what the sources' port and fix code uses, forced into the game's
   files ahead of precompiled.h by vs2005's Normal only (#4839). VC10 and later have all of it. */
#ifndef GTASA_PORT_VC8_H
#define GTASA_PORT_VC8_H

#if defined(_MSC_VER) && _MSC_VER < 1600 && !defined(static_assert)
/* C++11's static_assert, at namespace and block scope (where the sources use it): an array of -1 elements when the
   condition is false (error C2118), a typedef that may repeat (the same type) when it's true */
#define GTASA_VC8_JOIN2(a, b) a##b
#define GTASA_VC8_JOIN(a, b) GTASA_VC8_JOIN2(a, b)
#define static_assert(condition, message) typedef char GTASA_VC8_JOIN(gtasa_static_assert_, __LINE__)[(condition) ? 1 : -1]
#endif

#endif
