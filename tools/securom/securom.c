/* The SecuROM pass (#4822, the user's option 2 of 2026-12-03): SecuROM's re-encoding of the dual and equivalent
 * functions it rewrote, applied to cl 13's code in the patcher's output (tools/postlink/postlink.c), in place, so the
 * matching build links them from src/ and is still the compact exe byte for byte. It is tools/securom.py's --apply
 * in C, byte for byte (securom.py --check-tool compares the two), and the Compact build's last post-build step.
 *
 * usage: securom.exe <exe> <map> <root> [--objects <folder>]... [--ml <ML.EXE>] [--work <folder>]
 *                    [--compact <compact exe>] [--dump-ml <file>]
 *
 * <exe> is the patcher's output of LINK's link, rewritten in place; <map> LINK's map of it; <root> the repository,
 * whose files it reads:
 * - SECUROM_TABLE: which functions the pass rewrites (those not refused), each one's slot size, whether SecuROM moved
 *   it or patched single instructions of it and the patched ranges, its SecuROM sequences and tail (the slot sizes
 *   were config/functions.csv's and the kinds rewritten.csv's until #4886);
 * - asm/securom/<address>.asm: SecuROM's own bytes in a slot (tools/securom_bytes.py's grammar);
 * - link/gta_sa.sha256: the compact exe's sha256, which the result is held to.
 * Each function's code size is its COMDAT's code in the object LINK's map has it from (coff.code_size), the object
 * found in the --objects folders (build\src) by the map's name for it. The map's symbols at the function's address
 * are tried in the map's order, publics first: the pass works where the link put each function, which is its
 * original address in the matching link (check-relocation.py's moved link takes securom.py's own pass instead).
 *
 * What securom.py does, as it does it: capstone's text of cl's linked code (capstone's C library, built from its
 * original source release, thirdparty/capstone-4.0.2), as MASM spells it, with a label for each instruction and the
 * branches to labels, assembled in one run of ML (deps\vc7\BIN\ML.EXE unless --ml says), with SecuROM's sequences
 * put in, the padding a short jmp skips as nops, and in a patched function only the instructions its ranges touch
 * re-assembled, each on its own. A function ML has an error in is taken out of the batch, which is run again
 * without it. --work is where ML's batch and object go (the exe's folder by default), --compact compares each slot
 * with the compact exe's so a wrong one is named, and --dump-ml writes ML's last batch for securom.py --check-tool.
 *
 * Plain C for cl 13 and its C runtime (spawnv to run ML): it runs on Windows XP and through wine. Exit status 0
 * when every function was rewritten and the exe is link/gta_sa.sha256's. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdarg.h>
#include <process.h>
#include <io.h>
#include <fcntl.h>

#include <capstone/capstone.h>

#define SECUROM_TABLE "tools\\securom\\securom.csv"
#define PIECES "asm\\securom"
#define TARGET "link\\gta_sa.sha256"
#define DEFAULT_ML "deps\\vc7\\BIN\\ML.EXE"

#define NOP 0x90
#define REL32 0x14
#define EXECUTE 0x20000000UL
#define PATH_SIZE 1024
#define ERROR_SIZE 512
#define MAX_FOLDERS 16

typedef unsigned char byte;
typedef unsigned long u32;

/* ---------------------------------------------------------------------------------------------------------------- */
/* small helpers */

static void die(const char *format, ...)
{
    va_list ap;
    va_start(ap, format);
    fprintf(stderr, "securom: ");
    vfprintf(stderr, format, ap);
    fprintf(stderr, "\n");
    va_end(ap);
    exit(1);
}

static void *xmalloc(size_t size)
{
    void *p = malloc(size ? size : 1);
    if (!p)
        die("out of memory");
    return p;
}

static void *xrealloc(void *p, size_t size)
{
    p = realloc(p, size ? size : 1);
    if (!p)
        die("out of memory");
    return p;
}

static char *xstrdup(const char *s)
{
    char *p = (char *)xmalloc(strlen(s) + 1);
    strcpy(p, s);
    return p;
}

static char *format(const char *f, ...)
{
    char buffer[4096];
    va_list ap;
    va_start(ap, f);
    _vsnprintf(buffer, sizeof buffer - 1, f, ap);
    buffer[sizeof buffer - 1] = 0;
    va_end(ap);
    return xstrdup(buffer);
}

static u32 get16(const byte *at)
{
    return (u32)at[0] | (u32)at[1] << 8;
}

static u32 get32(const byte *at)
{
    return (u32)at[0] | (u32)at[1] << 8 | (u32)at[2] << 16 | (u32)at[3] << 24;
}

static void put32(byte *at, u32 value)
{
    at[0] = (byte)value;
    at[1] = (byte)(value >> 8);
    at[2] = (byte)(value >> 16);
    at[3] = (byte)(value >> 24);
}

static byte *read_file(const char *path, long *size)
{
    FILE *f = fopen(path, "rb");
    byte *data;
    long n;
    if (!f)
        return NULL;
    fseek(f, 0, SEEK_END);
    n = ftell(f);
    fseek(f, 0, SEEK_SET);
    data = (byte *)xmalloc(n + 1);
    if (n && fread(data, 1, n, f) != (size_t)n)
        die("can't read %s", path);
    data[n] = 0;
    fclose(f);
    *size = n;
    return data;
}

static void write_file(const char *path, const void *data, long size)
{
    FILE *f = fopen(path, "wb");
    if (!f || (size && fwrite(data, 1, size, f) != (size_t)size) || fclose(f))
        die("can't write %s", path);
}

static char *join(const char *folder, const char *name)
{
    size_t n = strlen(folder);
    if (n && (folder[n - 1] == '\\' || folder[n - 1] == '/'))
        return format("%s%s", folder, name);
    return format("%s\\%s", folder, name);
}

static int is_hex(int c)
{
    return (c >= '0' && c <= '9') || (c >= 'a' && c <= 'f');
}

/* a lowercase hex number, all of the string */
static int parse_hex(const char *s, u32 *value)
{
    u32 v = 0;
    if (!*s)
        return 0;
    for (; *s; s++) {
        if (!is_hex(*s))
            return 0;
        v = v << 4 | (u32)(*s <= '9' ? *s - '0' : *s - 'a' + 10);
    }
    *value = v;
    return 1;
}

/* a growing byte buffer */
typedef struct {
    byte *data;
    long size, room;
} Bytes;

static void bytes_add(Bytes *b, const byte *data, long size)
{
    if (b->size + size > b->room) {
        b->room = (b->size + size) * 2 + 64;
        b->data = (byte *)xrealloc(b->data, b->room);
    }
    if (size)
        memcpy(b->data + b->size, data, size);
    b->size += size;
}

static void bytes_fill(Bytes *b, byte value, long count)
{
    while (count-- > 0)
        bytes_add(b, &value, 1);
}

/* a growing list of strings */
typedef struct {
    char **items;
    int count, room;
} Strings;

static void strings_add(Strings *s, char *item)
{
    if (s->count == s->room) {
        s->room = s->room * 2 + 16;
        s->items = (char **)xrealloc(s->items, s->room * sizeof *s->items);
    }
    s->items[s->count++] = item;
}

/* ---------------------------------------------------------------------------------------------------------------- */
/* CSV: the comma-separated fields of a line, a quoted one with "" for a quote, as Python's csv reads them */

static int csv_fields(char *line, char **fields, int most)
{
    int count = 0;
    char *in = line, *out;
    size_t n = strlen(line);
    while (n && (line[n - 1] == '\n' || line[n - 1] == '\r'))
        line[--n] = 0;
    for (;;) {
        if (count == most)
            return count;
        fields[count++] = out = in;
        if (*in == '"') {
            in++;
            for (;;) {
                if (!*in)
                    break;
                if (*in == '"') {
                    if (in[1] == '"') {
                        *out++ = '"';
                        in += 2;
                        continue;
                    }
                    in++;
                    break;
                }
                *out++ = *in++;
            }
            while (*in && *in != ',')
                *out++ = *in++;
        } else {
            while (*in && *in != ',')
                out++, in++;
        }
        if (!*in) {
            *out = 0;
            return count;
        }
        *out = 0;
        in++;
    }
}

/* the lines of a file, each a string of its own (the data is changed in place) */
static char **lines_of(char *text, int *count)
{
    Strings s = {0};
    char *p = text;
    while (*p) {
        char *end = strchr(p, '\n');
        strings_add(&s, p);
        if (!end)
            break;
        *end = 0;
        p = end + 1;
    }
    *count = s.count;
    return s.items;
}

/* ---------------------------------------------------------------------------------------------------------------- */
/* sha256, for link/gta_sa.sha256 */

static const u32 SHA_K[64] = {
    0x428a2f98UL, 0x71374491UL, 0xb5c0fbcfUL, 0xe9b5dba5UL, 0x3956c25bUL, 0x59f111f1UL, 0x923f82a4UL, 0xab1c5ed5UL,
    0xd807aa98UL, 0x12835b01UL, 0x243185beUL, 0x550c7dc3UL, 0x72be5d74UL, 0x80deb1feUL, 0x9bdc06a7UL, 0xc19bf174UL,
    0xe49b69c1UL, 0xefbe4786UL, 0x0fc19dc6UL, 0x240ca1ccUL, 0x2de92c6fUL, 0x4a7484aaUL, 0x5cb0a9dcUL, 0x76f988daUL,
    0x983e5152UL, 0xa831c66dUL, 0xb00327c8UL, 0xbf597fc7UL, 0xc6e00bf3UL, 0xd5a79147UL, 0x06ca6351UL, 0x14292967UL,
    0x27b70a85UL, 0x2e1b2138UL, 0x4d2c6dfcUL, 0x53380d13UL, 0x650a7354UL, 0x766a0abbUL, 0x81c2c92eUL, 0x92722c85UL,
    0xa2bfe8a1UL, 0xa81a664bUL, 0xc24b8b70UL, 0xc76c51a3UL, 0xd192e819UL, 0xd6990624UL, 0xf40e3585UL, 0x106aa070UL,
    0x19a4c116UL, 0x1e376c08UL, 0x2748774cUL, 0x34b0bcb5UL, 0x391c0cb3UL, 0x4ed8aa4aUL, 0x5b9cca4fUL, 0x682e6ff3UL,
    0x748f82eeUL, 0x78a5636fUL, 0x84c87814UL, 0x8cc70208UL, 0x90befffaUL, 0xa4506cebUL, 0xbef9a3f7UL, 0xc67178f2UL,
};

#define ROTR(x, n) ((((x) >> (n)) | ((x) << (32 - (n)))) & 0xffffffffUL)

static void sha_block(u32 *h, const byte *block)
{
    u32 w[64], a, b, c, d, e, f, g, k, t1, t2;
    int i;
    for (i = 0; i < 16; i++)
        w[i] = (u32)block[i * 4] << 24 | (u32)block[i * 4 + 1] << 16 | (u32)block[i * 4 + 2] << 8 | block[i * 4 + 3];
    for (i = 16; i < 64; i++) {
        u32 s0 = ROTR(w[i - 15], 7) ^ ROTR(w[i - 15], 18) ^ (w[i - 15] >> 3);
        u32 s1 = ROTR(w[i - 2], 17) ^ ROTR(w[i - 2], 19) ^ (w[i - 2] >> 10);
        w[i] = (w[i - 16] + s0 + w[i - 7] + s1) & 0xffffffffUL;
    }
    a = h[0], b = h[1], c = h[2], d = h[3], e = h[4], f = h[5], g = h[6], k = h[7];
    for (i = 0; i < 64; i++) {
        t1 = (k + (ROTR(e, 6) ^ ROTR(e, 11) ^ ROTR(e, 25)) + ((e & f) ^ (~e & g)) + SHA_K[i] + w[i]) & 0xffffffffUL;
        t2 = ((ROTR(a, 2) ^ ROTR(a, 13) ^ ROTR(a, 22)) + ((a & b) ^ (a & c) ^ (b & c))) & 0xffffffffUL;
        k = g, g = f, f = e, e = (d + t1) & 0xffffffffUL, d = c, c = b, b = a, a = (t1 + t2) & 0xffffffffUL;
    }
    h[0] = (h[0] + a) & 0xffffffffUL, h[1] = (h[1] + b) & 0xffffffffUL, h[2] = (h[2] + c) & 0xffffffffUL;
    h[3] = (h[3] + d) & 0xffffffffUL, h[4] = (h[4] + e) & 0xffffffffUL, h[5] = (h[5] + f) & 0xffffffffUL;
    h[6] = (h[6] + g) & 0xffffffffUL, h[7] = (h[7] + k) & 0xffffffffUL;
}

static void sha256_hex(const byte *data, long size, char *out)
{
    u32 h[8] = {0x6a09e667UL, 0xbb67ae85UL, 0x3c6ef372UL, 0xa54ff53aUL,
                0x510e527fUL, 0x9b05688cUL, 0x1f83d9abUL, 0x5be0cd19UL};
    byte tail[128];
    long full = size / 64 * 64, rest = size - full, i, padded;
    unsigned long bits_high = (unsigned long)size >> 29, bits_low = (unsigned long)size << 3;
    for (i = 0; i < full; i += 64)
        sha_block(h, data + i);
    memset(tail, 0, sizeof tail);
    memcpy(tail, data + full, rest);
    tail[rest] = 0x80;
    padded = rest + 9 <= 64 ? 64 : 128;
    tail[padded - 8] = (byte)(bits_high >> 24), tail[padded - 7] = (byte)(bits_high >> 16);
    tail[padded - 6] = (byte)(bits_high >> 8), tail[padded - 5] = (byte)bits_high;
    tail[padded - 4] = (byte)(bits_low >> 24), tail[padded - 3] = (byte)(bits_low >> 16);
    tail[padded - 2] = (byte)(bits_low >> 8), tail[padded - 1] = (byte)bits_low;
    sha_block(h, tail);
    if (padded == 128)
        sha_block(h, tail + 64);
    for (i = 0; i < 8; i++)
        sprintf(out + i * 8, "%08lx", h[i]);
}

/* ---------------------------------------------------------------------------------------------------------------- */
/* COFF objects (tools/coff.py's reading) */

typedef struct {
    char name[9];
    u32 flags;
    const byte *data;
    u32 size;
    const byte *relocations;
    int relocation_count;
} Section;

typedef struct {
    const char *name;
    int section;
    u32 value;
} Symbol;

typedef struct {
    char *path;
    byte *data;
    long size;
    int section_count;
    Section *sections;
    int symbol_count;
    Symbol *symbols; /* by index; an aux record's has no name */
} Object;

static void load_object(Object *o, const char *path)
{
    u32 table, strings, i;
    o->path = xstrdup(path);
    o->data = read_file(path, &o->size);
    if (!o->data)
        die("can't read %s", path);
    if (o->size < 20)
        die("%s isn't an object", path);
    o->section_count = (int)get16(o->data + 2);
    table = get32(o->data + 8);
    o->symbol_count = (int)get32(o->data + 12);
    strings = table + o->symbol_count * 18;
    o->sections = (Section *)xmalloc(o->section_count * sizeof(Section));
    for (i = 0; i < (u32)o->section_count; i++) {
        const byte *h = o->data + 20 + get16(o->data + 16) + i * 40;
        Section *s = &o->sections[i];
        memcpy(s->name, h, 8);
        s->name[8] = 0;
        s->size = get32(h + 16);
        s->flags = get32(h + 36);
        s->data = (s->flags & 0x80) ? NULL : o->data + get32(h + 20);
        s->relocations = o->data + get32(h + 24);
        s->relocation_count = (int)get16(h + 32);
    }
    o->symbols = (Symbol *)xmalloc((o->symbol_count + 1) * sizeof(Symbol));
    memset(o->symbols, 0, (o->symbol_count + 1) * sizeof(Symbol));
    for (i = 0; i < (u32)o->symbol_count;) {
        const byte *s = o->data + table + i * 18;
        int aux = s[17];
        if (get32(s) == 0)
            o->symbols[i].name = (const char *)o->data + strings + get32(s + 4);
        else {
            char *name = (char *)xmalloc(9);
            memcpy(name, s, 8);
            name[8] = 0;
            o->symbols[i].name = name;
        }
        o->symbols[i].value = get32(s + 8);
        o->symbols[i].section = (short)get16(s + 12);
        i += 1 + aux;
    }
}

/* how much of a section is code: cl pads them to 16 bytes with nops (coff.code_size) */
static u32 code_size(const Section *s)
{
    u32 size = s->size;
    int i;
    if (s->data)
        while (size && s->data[size - 1] == NOP)
            size--;
    else
        size = 0;
    for (i = 0; i < s->relocation_count; i++) {
        u32 end = get32(s->relocations + i * 10) + 4;
        if (end > size)
            size = end;
    }
    return size;
}

/* the objects read so far, by path */
static Object **objects;
static int object_count;

static Object *object_at(const char *path)
{
    int i;
    for (i = 0; i < object_count; i++)
        if (!strcmp(objects[i]->path, path))
            return objects[i];
    objects = (Object **)xrealloc(objects, (object_count + 1) * sizeof *objects);
    objects[object_count] = (Object *)xmalloc(sizeof(Object));
    load_object(objects[object_count], path);
    return objects[object_count++];
}

/* ---------------------------------------------------------------------------------------------------------------- */
/* the executable: where each section's bytes are in the file (build.file_ranges) */

typedef struct {
    u32 start, end, raw;
} Range;

static Range *ranges;
static int range_count;

static void file_ranges(const byte *data, long size)
{
    u32 pe, count, base, table, i;
    if (size < 0x40)
        die("the exe is too short");
    pe = get32(data + 0x3c);
    count = get16(data + pe + 6);
    base = get32(data + pe + 52);
    table = pe + 24 + get16(data + pe + 20);
    ranges = (Range *)xmalloc(count * sizeof(Range));
    range_count = (int)count;
    for (i = 0; i < count; i++) {
        const byte *h = data + table + i * 40;
        u32 vsize = get32(h + 8), address = get32(h + 12), raw_size = get32(h + 16), raw = get32(h + 20);
        u32 n = vsize ? vsize : raw_size;
        if (n > raw_size)
            n = raw_size;
        ranges[i].start = base + address;
        ranges[i].end = base + address + n;
        ranges[i].raw = raw;
    }
}

static int file_offset(u32 address, long *offset)
{
    int i;
    for (i = 0; i < range_count; i++)
        if (ranges[i].start <= address && address < ranges[i].end) {
            *offset = (long)(ranges[i].raw + address - ranges[i].start);
            return 1;
        }
    return 0;
}

/* ---------------------------------------------------------------------------------------------------------------- */
/* LINK's map: its symbols in its order, publics then statics (postlink.link_functions) */

typedef struct {
    char *name, *object;
    u32 address;
} MapSymbol;

static MapSymbol *map_symbols;
static int map_count;

static void read_map(const char *path)
{
    long size;
    char *text = (char *)read_file(path, &size);
    char **lines;
    int count, i;
    if (!text)
        die("can't read %s", path);
    lines = lines_of(text, &count);
    map_symbols = (MapSymbol *)xmalloc(count * sizeof(MapSymbol));
    for (i = 0; i < count; i++) {
        char *line = lines[i], *tokens[8], *p;
        int n = 0, j, k;
        u32 address;
        size_t len = strlen(line);
        while (len && (line[len - 1] == '\r' || line[len - 1] == ' ' || line[len - 1] == '\t'))
            line[--len] = 0;
        /* " ssss:oooooooo  name  address [f ][i ] object" */
        if (line[0] != ' ' || len < 15)
            continue;
        for (j = 1; j <= 13; j++)
            if (j == 5 ? line[j] != ':' : !is_hex(line[j]))
                break;
        if (j <= 13)
            continue;
        for (p = strtok(line + 1, " \t"); p && n < 8; p = strtok(NULL, " \t"))
            tokens[n++] = p;
        if (n < 4 || n > 6 || strlen(tokens[0]) != 13 || strlen(tokens[2]) != 8 || !parse_hex(tokens[2], &address))
            continue;
        k = 3;
        if (k < n - 1 && !strcmp(tokens[k], "f"))
            k++;
        if (k < n - 1 && !strcmp(tokens[k], "i"))
            k++;
        if (k != n - 1)
            continue;
        for (p = tokens[n - 1]; *p; p++)
            if (*p >= 'A' && *p <= 'Z')
                *p = (char)(*p - 'A' + 'a');
        map_symbols[map_count].name = tokens[1];
        map_symbols[map_count].object = tokens[n - 1];
        map_symbols[map_count].address = address;
        map_count++;
    }
}

static char *folders[MAX_FOLDERS];
static int folder_count;

/* how much of the function LINK put at an address is cl's code: its COMDAT's, from the object the map has it from,
 * in the first --objects folder that has that object (postlink.link_layout) */
static int linked_size(u32 address, u32 *size)
{
    int i, f, s;
    for (i = 0; i < map_count; i++) {
        const char *member;
        Object *o = NULL;
        if (map_symbols[i].address != address)
            continue;
        /* a library's member is lib:member.obj in the map */
        member = strrchr(map_symbols[i].object, ':');
        member = member ? member + 1 : map_symbols[i].object;
        for (f = 0; f < folder_count && !o; f++) {
            char *path = join(folders[f], member);
            FILE *test = fopen(path, "rb");
            if (test) {
                fclose(test);
                o = object_at(path);
            }
            free(path);
        }
        if (!o)
            continue;
        for (s = 0; s < o->symbol_count; s++)
            if (o->symbols[s].name && o->symbols[s].section > 0 && !strcmp(o->symbols[s].name, map_symbols[i].name)
                && o->symbols[s].section <= o->section_count) {
                *size = code_size(&o->sections[o->symbols[s].section - 1]);
                return 1;
            }
    }
    return 0;
}

/* ---------------------------------------------------------------------------------------------------------------- */
/* the data: the table, asm/securom/ */

#define NEAR 1
#define SPLICE 2

typedef struct {
    int kind;
    u32 low, high, slot_low, slot_high; /* NEAR: low is cl's offset */
    const byte *spliced;
    long spliced_size;
} Sequence;

typedef struct {
    u32 offset;
    byte *data;
    long size;
} Piece;

typedef struct {
    u32 address;
    char *tail, *sequences;
    int refused;
    /* its kind and patched ranges */
    int moved, has_kind;
    u32 *patched; /* low, high pairs */
    int patched_count;
    u32 slot;
    int has_slot;
} Row;

static Row *rows;
static int row_count;

static Row *row_of(u32 address)
{
    int lo = 0, hi = row_count - 1;
    while (lo <= hi) {
        int mid = (lo + hi) / 2;
        if (rows[mid].address == address)
            return &rows[mid];
        if (rows[mid].address < address)
            lo = mid + 1;
        else
            hi = mid - 1;
    }
    return NULL;
}

static int compare_rows(const void *a, const void *b)
{
    u32 x = ((const Row *)a)->address, y = ((const Row *)b)->address;
    return x < y ? -1 : x > y;
}

static char **read_csv(const char *root, const char *name, int *count, const char *header)
{
    char *path = join(root, name), **lines;
    long size;
    char *text = (char *)read_file(path, &size);
    if (!text)
        die("can't read %s", path);
    lines = lines_of(text, count);
    if (!*count || strncmp(lines[0], header, strlen(header)))
        die("%s doesn't start with %s", path, header);
    free(path);
    return lines;
}

static void read_data(const char *root)
{
    /* the table alone (#4886): which function each row is (status, source, symbol), its slot's size, kind and
     * patched ranges (rewritten.csv's and config/functions.csv's until then), its funclets, then what securom.py
     * found: the tail, the sequences, the funclets' fill and why it's refused */
    char **lines, *fields[12], *p;
    int count, i, n;
    lines = read_csv(root, SECUROM_TABLE, &count,
                     "address,status,source,symbol,size,kind,ranges,funclets,tail,sequences,funclet_fill,refused");
    rows = (Row *)xmalloc(count * sizeof(Row));
    for (i = 1; i < count; i++) {
        Row *r = &rows[row_count];
        if (!lines[i][0] || lines[i][0] == '\r')
            continue;
        memset(r, 0, sizeof *r);
        n = csv_fields(lines[i], fields, 12);
        if (n < 12 || !parse_hex(fields[0], &r->address))
            die("%s line %d isn't a row", SECUROM_TABLE, i + 1);
        r->tail = fields[8];
        r->sequences = fields[9];
        r->refused = fields[11][0] != 0 && fields[11][0] != '\r';
        if (fields[4][0]) {
            if (!parse_hex(fields[4], &r->slot))
                die("%s line %d: its size isn't hexadecimal", SECUROM_TABLE, i + 1);
            r->has_slot = 1;
        }
        if (fields[5][0]) {
            r->has_kind = 1;
            r->moved = !strcmp(fields[5], "moved");
            r->patched = (u32 *)xmalloc((strlen(fields[6]) / 2 + 2) * sizeof(u32));
            for (p = strtok(fields[6], " "); p; p = strtok(NULL, " ")) {
                char *dash = strchr(p, '-');
                if (!dash)
                    die("%s line %d: a range isn't low-high", SECUROM_TABLE, i + 1);
                *dash = 0;
                if (!parse_hex(p, &r->patched[r->patched_count])
                    || !parse_hex(dash + 1, &r->patched[r->patched_count + 1]))
                    die("%s line %d: a range isn't low-high", SECUROM_TABLE, i + 1);
                r->patched_count += 2;
            }
        }
        row_count++;
    }
    qsort(rows, row_count, sizeof(Row), compare_rows);
}

/* asm/securom/<address>.asm, securom_bytes.parse's grammar: comments, org 0<hex>h, db 0<xx>h(, 0<xx>h)*, end. Returns
 * the pieces, by offset, or NULL with why */
static Piece *read_pieces(const char *root, u32 address, int *count, char *why)
{
    char name[64], *path, *text, **lines;
    long size;
    int n, i, ended = 0, current = -1;
    Piece *pieces = NULL;
    *count = 0;
    sprintf(name, PIECES "\\%08lx.asm", address);
    path = join(root, name);
    text = (char *)read_file(path, &size);
    free(path);
    if (!text)
        return (Piece *)xmalloc(1);
    lines = lines_of(text, &n);
    for (i = 0; i < n; i++) {
        char *line = lines[i], *p;
        size_t len = strlen(line);
        u32 at;
        if (len && line[len - 1] == '\r')
            line[--len] = 0;
        if (!len)
            continue;
        if (line[0] == ';') {
            for (p = line + 1; *p; p++)
                if (*p < ' ' || *p > '~')
                    break;
            if (!*p)
                continue;
        }
        if (ended) {
            sprintf(why, "asm/securom line %d: something after the end", i + 1);
            return NULL;
        }
        if (!strcmp(line, "end")) {
            ended = 1;
            continue;
        }
        if (!strncmp(line, "org 0", 5) && len > 6 && line[len - 1] == 'h') {
            int j;
            line[len - 1] = 0;
            if (parse_hex(line + 5, &at)) {
                for (j = 0; j < *count; j++)
                    if (pieces[j].offset == at) {
                        sprintf(why, "asm/securom line %d: offset %lx twice", i + 1, at);
                        return NULL;
                    }
                pieces = (Piece *)xrealloc(pieces, (*count + 1) * sizeof(Piece));
                pieces[*count].offset = at;
                pieces[*count].data = NULL;
                pieces[*count].size = 0;
                current = (*count)++;
                continue;
            }
            line[len - 1] = 'h';
        }
        if (!strncmp(line, "db ", 3) && current >= 0) {
            /* 0xxh, then (", 0xxh")* */
            int good = 1, values = 0;
            byte found[256];
            p = line + 3;
            for (;;) {
                if (p[0] != '0' || !is_hex(p[1]) || !is_hex(p[2]) || p[3] != 'h' || values == 256) {
                    good = 0;
                    break;
                }
                found[values++] = (byte)((p[1] <= '9' ? p[1] - '0' : p[1] - 'a' + 10) << 4
                                         | (p[2] <= '9' ? p[2] - '0' : p[2] - 'a' + 10));
                p += 4;
                if (!*p)
                    break;
                if (p[0] != ',' || p[1] != ' ') {
                    good = 0;
                    break;
                }
                p += 2;
            }
            if (good) {
                Piece *c = &pieces[current];
                c->data = (byte *)xrealloc(c->data, c->size + values);
                memcpy(c->data + c->size, found, values);
                c->size += values;
                continue;
            }
        }
        sprintf(why, "asm/securom line %d: not an org, db, comment or end line", i + 1);
        return NULL;
    }
    if (!ended) {
        sprintf(why, "asm/securom has no end line");
        return NULL;
    }
    for (i = 0; i < *count; i++) {
        int j;
        for (j = 0; j < *count; j++)
            if (pieces[j].offset > pieces[i].offset && pieces[i].offset + pieces[i].size > pieces[j].offset) {
                sprintf(why, "asm/securom: the bytes at %lx run into those at %lx", pieces[i].offset, pieces[j].offset);
                return NULL;
            }
    }
    return pieces;
}

static Piece *piece_at(Piece *pieces, int count, u32 offset)
{
    int i;
    for (i = 0; i < count; i++)
        if (pieces[i].offset == offset)
            return &pieces[i];
    return NULL;
}

/* SecuROM's bytes from one offset of the slot to another (securom.piece) */
static int piece(Piece *pieces, int count, u32 low, u32 high, const byte **data, char *why)
{
    Piece *p;
    *data = (const byte *)"";
    if (high == low)
        return 1;
    p = piece_at(pieces, count, low);
    if (!p || p->size != (long)(high - low)) {
        sprintf(why, "asm/securom/ has no %lu bytes at +%lx", high - low, low);
        return 0;
    }
    *data = p->data;
    return 1;
}

/* the sequences column: near@<offset>, <low>-<high>=<low>-<high> (securom.parse_sequences) */
static int parse_sequences(const char *text, Sequence **out, int *count, char *why)
{
    char *copy = xstrdup(text), *p;
    Sequence *found = NULL;
    *count = 0;
    for (p = strtok(copy, " "); p; p = strtok(NULL, " ")) {
        Sequence s;
        memset(&s, 0, sizeof s);
        if (!strncmp(p, "near@", 5)) {
            s.kind = NEAR;
            if (!parse_hex(p + 5, &s.low))
                goto bad;
        } else {
            char *eq = strchr(p, '='), *d1, *d2;
            if (!eq)
                goto bad;
            *eq = 0;
            d1 = strchr(p, '-');
            d2 = strchr(eq + 1, '-');
            if (!d1 || !d2)
                goto bad;
            *d1 = *d2 = 0;
            s.kind = SPLICE;
            if (!parse_hex(p, &s.low) || !parse_hex(d1 + 1, &s.high) || !parse_hex(eq + 1, &s.slot_low)
                || !parse_hex(d2 + 1, &s.slot_high))
                goto bad;
        }
        found = (Sequence *)xrealloc(found, (*count + 1) * sizeof(Sequence));
        found[(*count)++] = s;
    }
    *out = found;
    free(copy);
    return 1;
bad:
    sprintf(why, "the table's sequence %s isn't one", p);
    free(copy);
    return 0;
}

/* ---------------------------------------------------------------------------------------------------------------- */
/* capstone, and the MASM of an instruction (securom.masm) */

static csh capstone;

typedef struct {
    cs_insn *insns;
    size_t count;
    u32 decoded; /* bytes */
} Decoded;

static void disasm(const byte *code, u32 size, u32 address, Decoded *d)
{
    size_t i;
    d->count = cs_disasm(capstone, code, size, address, 0, &d->insns);
    d->decoded = 0;
    for (i = 0; i < d->count; i++)
        d->decoded += d->insns[i].size;
}

static int is_padding(const cs_insn *i)
{
    const cs_x86 *x = &i->detail->x86;
    if ((i->size == 1 && i->bytes[0] == 0x90) || (i->size == 2 && i->bytes[0] == 0x8b && i->bytes[1] == 0xff))
        return 1;
    return !strcmp(i->mnemonic, "lea") && x->op_count == 2 && x->operands[1].mem.index == 0
           && x->operands[1].mem.disp == 0 && x->operands[0].reg == x->operands[1].mem.base;
}

static int is_jcc_short(byte b)
{
    return b >= 0x70 && b < 0x80;
}

static int is_short_only(byte b)
{
    return b >= 0xe0 && b < 0xe4;
}

static long signed_of(const byte *b, int size)
{
    if (size == 1)
        return (signed char)b[0];
    return (long)get32(b);
}

/* a relative branch's kind ("jcc", "jmp", "call", "short") and target, or 0 */
static const char *branch_of(const cs_insn *i, u32 *target)
{
    const byte *b = i->bytes;
    u32 next = (u32)i->address + i->size;
    if (is_jcc_short(b[0])) {
        *target = next + signed_of(b + 1, 1);
        return "jcc";
    }
    if (b[0] == 0x0f && b[1] >= 0x80 && b[1] < 0x90) {
        *target = next + signed_of(b + 2, 4);
        return "jcc";
    }
    if (b[0] == 0xeb) {
        *target = next + signed_of(b + 1, 1);
        return "jmp";
    }
    if (b[0] == 0xe9) {
        *target = next + signed_of(b + 1, 4);
        return "jmp";
    }
    if (b[0] == 0xe8) {
        *target = next + signed_of(b + 1, 4);
        return "call";
    }
    if (is_short_only(b[0])) {
        *target = next + signed_of(b + 1, 1);
        return "short";
    }
    return NULL;
}

static int is_fpu_arithmetic(const char *m, size_t n)
{
    static const char *names[] = {"fadd", "fmul", "fsub", "fsubr", "fdiv", "fdivr"};
    int i;
    for (i = 0; i < 6; i++)
        if (strlen(names[i]) == n && !strncmp(m, names[i], n))
            return 1;
    return 0;
}

/* (rep |repne |repe )?(stos|movs|scas|cmps|lods)[bwd], all of it */
static int is_string(const char *m)
{
    static const char *prefixes[] = {"", "rep ", "repne ", "repe "};
    static const char *names[] = {"stos", "movs", "scas", "cmps", "lods"};
    int p, n;
    for (p = 0; p < 4; p++) {
        size_t len = strlen(prefixes[p]);
        const char *rest = m + len;
        if (strncmp(m, prefixes[p], len))
            continue;
        if (strlen(rest) != 5 || (rest[4] != 'b' && rest[4] != 'w' && rest[4] != 'd'))
            continue;
        for (n = 0; n < 5; n++)
            if (!strncmp(rest, names[n], 4))
                return 1;
    }
    return 0;
}

/* an instruction that isn't a relative branch as MASM: capstone's text, with MASM's numbers, ds: on an absolute
 * memory operand, and what ML spells otherwise */
static char *masm(const cs_insn *i)
{
    char mnemonic[64], ops[512], step[1024], out[1100];
    const char *p;
    char *o;
    size_t n;
    strcpy(mnemonic, i->mnemonic);
    strcpy(ops, i->op_str);
    if (!strcmp(mnemonic, "pushal"))
        strcpy(mnemonic, "pushad");
    else if (!strcmp(mnemonic, "popal"))
        strcpy(mnemonic, "popad");
    if (!strcmp(mnemonic, "int3"))
        return xstrdup("int 3");
    if (is_string(mnemonic))
        ops[0] = 0;
    if (strlen(ops) == 5 && !strncmp(ops, "st(", 3) && ops[3] >= '0' && ops[3] <= '9' && ops[4] == ')') {
        n = strlen(mnemonic);
        if (is_fpu_arithmetic(mnemonic, n)) {
            sprintf(step, "st(0), %s", ops);
            strcpy(ops, step);
        } else if (n && mnemonic[n - 1] == 'p' && is_fpu_arithmetic(mnemonic, n - 1))
            strcat(ops, ", st(0)");
    }
    /* xword ptr is tbyte ptr */
    for (p = ops, o = step; *p;) {
        if (!strncmp(p, "xword ptr", 9)) {
            memcpy(o, "tbyte ptr", 9);
            o += 9, p += 9;
        } else
            *o++ = *p++;
    }
    *o = 0;
    /* [0x...] that isn't after a segment (x s:) is ds:[0x...] */
    for (p = step, o = ops; *p;) {
        if (*p == '[' && p[1] == '0' && p[2] == 'x' && is_hex(p[3])) {
            const char *q = p + 3;
            while (is_hex(*q))
                q++;
            if (*q == ']' && !(p - step >= 3 && p[-3] >= 'a' && p[-3] <= 'z' && p[-2] == 's' && p[-1] == ':')) {
                memcpy(o, "ds:", 3);
                o += 3;
            }
        }
        *o++ = *p++;
    }
    *o = 0;
    /* 0x<hex> is 0<HEX>h */
    for (p = ops, o = step; *p;) {
        if (p[0] == '0' && p[1] == 'x' && is_hex(p[2])) {
            unsigned __int64 v = 0;
            p += 2;
            while (is_hex(*p)) {
                v = v << 4 | (unsigned)(*p <= '9' ? *p - '0' : *p - 'a' + 10);
                p++;
            }
            o += sprintf(o, "0%I64Xh", v);
        } else
            *o++ = *p++;
    }
    *o = 0;
    sprintf(out, "%s %s", mnemonic, step);
    /* strip */
    for (o = out + strlen(out); o > out && (o[-1] == ' ' || o[-1] == '\t');)
        *--o = 0;
    for (p = out; *p == ' ' || *p == '\t'; p++)
        ;
    return xstrdup(p);
}

/* db lines of bytes, 16 to a line (securom.db) */
static void db_lines(Strings *lines, const byte *data, long size)
{
    long n, j;
    for (n = 0; n < size; n += 16) {
        char line[16 * 5 + 8], *o = line;
        o += sprintf(o, "db ");
        for (j = n; j < size && j < n + 16; j++)
            o += sprintf(o, j > n ? ",0%Xh" : "0%Xh", data[j]);
        strings_add(lines, xstrdup(line));
    }
}

/* ---------------------------------------------------------------------------------------------------------------- */
/* a function as items (securom.plan) */

typedef struct {
    u32 address, end;
    int has_end;
    Strings text;
    int is_branch;
    const char *kind;
    char mnemonic[32];
    u32 target;
    int is_near, pads;
    int sequence;
    /* once assembled */
    long offset;
    long size;
} Item;

typedef struct {
    Item *items;
    int count, room;
} Items;

static Item *items_insert(Items *list, int at)
{
    if (list->count == list->room) {
        list->room = list->room * 2 + 32;
        list->items = (Item *)xrealloc(list->items, list->room * sizeof(Item));
    }
    memmove(list->items + at + 1, list->items + at, (list->count - at) * sizeof(Item));
    list->count++;
    memset(&list->items[at], 0, sizeof(Item));
    list->items[at].sequence = -1;
    return &list->items[at];
}

static int internal_references(const Decoded *d, u32 start, u32 end, char *why)
{
    size_t n;
    int j;
    for (n = 0; n < d->count; n++) {
        const cs_insn *i = &d->insns[n];
        const byte *b = i->bytes;
        if (b[0] == 0xe8 || b[0] == 0xe9 || b[0] == 0xeb || is_jcc_short(b[0]) || is_short_only(b[0])
            || (b[0] == 0x0f && b[1] >= 0x80 && b[1] < 0x90))
            continue;
        for (j = 0; j < i->detail->x86.op_count; j++) {
            const cs_x86_op *op = &i->detail->x86.operands[j];
            u32 value;
            if (op->type == X86_OP_IMM)
                value = (u32)op->imm;
            else if (op->type == X86_OP_MEM)
                value = (u32)op->mem.disp;
            else
                continue;
            if (start <= value && value < end) {
                sprintf(why, "%lx refers to %lx, inside the function", (u32)i->address, value);
                return 0;
            }
        }
    }
    return 1;
}

static int find_item(const Items *list, u32 address)
{
    int n;
    for (n = 0; n < list->count; n++)
        if (list->items[n].address == address)
            return n;
    return -1;
}

static int plan(const byte *code, u32 size, u32 address, const Sequence *sequences, int sequence_count, Items *out,
                char *why)
{
    Decoded d;
    u32 end = address + size, skip_until = 0;
    int skipping = 0, n, s;
    size_t k;
    Items list = {0};
    disasm(code, size, address, &d);
    if (d.decoded != size) {
        sprintf(why, "%lx: capstone decodes %lu of %lu bytes", address, d.decoded, size);
        return 0;
    }
    if (!internal_references(&d, address, end, why))
        return 0;
    for (k = 0; k < d.count; k++) {
        const cs_insn *i = &d.insns[k];
        u32 target, here = (u32)i->address;
        const char *kind;
        Item *item;
        if (skipping && here < skip_until)
            continue;
        skipping = 0;
        kind = branch_of(i, &target);
        if (kind && !strcmp(kind, "jmp") && i->bytes[0] == 0xeb && target > here + i->size) {
            size_t j, last = k;
            int all = 1;
            for (j = k + 1; j < d.count && (u32)d.insns[j].address < target; j++) {
                last = j;
                if (!is_padding(&d.insns[j]))
                    all = 0;
            }
            if (last > k && (u32)d.insns[last].address + d.insns[last].size == target && all) {
                /* the padding a jmp skips is nops: SecuROM's, as ML would shorten the leas */
                item = items_insert(&list, list.count);
                item->address = here, item->end = target, item->has_end = 1;
                item->is_branch = 1, item->kind = "jmp", item->target = target;
                strcpy(item->mnemonic, "jmp");
                item->pads = (int)(target - here - i->size);
                skip_until = target, skipping = 1;
                continue;
            }
        }
        item = items_insert(&list, list.count);
        item->address = here, item->end = here + i->size, item->has_end = 1;
        if (kind) {
            item->is_branch = 1, item->kind = kind, item->target = target;
            strncpy(item->mnemonic, i->mnemonic, sizeof item->mnemonic - 1);
        } else
            strings_add(&item->text, masm(i));
    }
    cs_free(d.insns, d.count);
    for (n = 0; n < list.count; n++) {
        Item *item = &list.items[n];
        if (item->is_branch && address <= item->target && item->target < end && find_item(&list, item->target) < 0) {
            sprintf(why, "%lx branches to %lx, which isn't an instruction", item->address, item->target);
            return 0;
        }
    }
    for (s = 0; s < sequence_count; s++) {
        const Sequence *q = &sequences[s];
        int first = -1, last = -1;
        Item *put;
        if (q->kind == NEAR) {
            n = find_item(&list, address + q->low);
            if (n < 0 || !list.items[n].is_branch || list.items[n].pads
                || (strcmp(list.items[n].kind, "jmp") && strcmp(list.items[n].kind, "jcc"))) {
                sprintf(why, "%lx isn't a branch SecuROM can lay out near", address + q->low);
                return 0;
            }
            list.items[n].is_near = 1;
            continue;
        }
        first = find_item(&list, address + q->low);
        if (q->high > q->low)
            for (n = 0; n < list.count; n++)
                if (list.items[n].has_end && list.items[n].end == address + q->high) {
                    last = n;
                    break;
                }
        if (first < 0 || (q->high > q->low && (last < 0 || last < first))) {
            sprintf(why, "%lx-%lx isn't whole instructions of cl's", address + q->low, address + q->high);
            return 0;
        }
        /* a branch to what's replaced goes to the start of what's put there, and to what something's put in before
         * goes to what's put in */
        if (q->high > q->low) {
            memmove(list.items + first + 1, list.items + last + 1, (list.count - last - 1) * sizeof(Item));
            list.count -= last - first;
            memset(&list.items[first], 0, sizeof(Item));
            put = &list.items[first];
        } else
            put = items_insert(&list, first);
        put->address = address + q->low;
        put->has_end = q->high > q->low;
        put->end = address + q->high;
        put->sequence = s;
        db_lines(&put->text, q->spliced, q->spliced_size);
    }
    for (n = 0; n < list.count; n++) {
        Item *item = &list.items[n];
        if (item->is_branch && address <= item->target && item->target < end && find_item(&list, item->target) < 0) {
            sprintf(why, "%lx branches to %lx, which a sequence replaces", item->address, item->target);
            return 0;
        }
    }
    *out = list;
    return 1;
}

/* ---------------------------------------------------------------------------------------------------------------- */
/* the jobs, and ML's batch (securom.reassemble) */

typedef struct {
    u32 original, at; /* the table's address, where it's linked */
    Row *row;
    const byte *code;
    u32 size;
    u32 *patched; /* moved along to at */
    int patched_count;
    Sequence *sequences;
    int sequence_count;
    Piece *pieces;
    int piece_count;
    /* moved */
    Items items;
    /* patched: the instructions its ranges touch */
    Decoded touched_all;
    cs_insn **touched;
    int touched_count;
    Bytes *instructions; /* each touched instruction as ML made it */
    /* the result */
    int failed;
    char *why;
    Bytes out;
} Job;

static Job *jobs;
static int job_count;

static void fail_job(Job *j, const char *why)
{
    if (!j->failed) {
        j->failed = 1;
        j->why = xstrdup(why);
    }
}

static int compare_strings(const void *a, const void *b)
{
    return strcmp(*(char *const *)a, *(char *const *)b);
}

typedef struct {
    int start, stop;
    Job *job;
} Span;

static Strings externs;

static void add_extern(const char *name)
{
    int i;
    for (i = 0; i < externs.count; i++)
        if (!strcmp(externs.items[i], name))
            return;
    strings_add(&externs, xstrdup(name));
}

static char *label_of(Job *j, u32 target)
{
    u32 end = j->at + j->size;
    int n;
    if (target == end)
        return format("E%lx", j->at);
    if (j->at <= target && target < end) {
        n = find_item(&j->items, target);
        return format("I%lx_%x", j->at, n);
    }
    add_extern(format("X%lx", target));
    return format("X%lx", target);
}

static void masm_function(Job *j, Strings *body)
{
    int n, t;
    strings_add(body, format("F%lx:", j->at));
    for (n = 0; n < j->items.count; n++) {
        Item *item = &j->items.items[n];
        strings_add(body, format("I%lx_%x:", j->at, n));
        if (!item->is_branch) {
            for (t = 0; t < item->text.count; t++)
                strings_add(body, item->text.items[t]);
            continue;
        }
        if (item->pads) {
            byte nops[256];
            memset(nops, NOP, sizeof nops);
            strings_add(body, format("jmp short %s", label_of(j, item->target)));
            db_lines(body, nops, item->pads);
        } else if ((!strcmp(item->kind, "jmp") || !strcmp(item->kind, "jcc")) && item->is_near)
            strings_add(body, format("%s near ptr %s", item->mnemonic, label_of(j, item->target)));
        else
            strings_add(body, format("%s %s", item->mnemonic, label_of(j, item->target)));
    }
    strings_add(body, format("E%lx:", j->at));
}

static const char *ML_HEADER[] = {
    ".686p", ".xmm", "option dotname", "option casemap:none",
    "assume cs:nothing, ds:nothing, es:nothing, ss:nothing, fs:nothing, gs:nothing",
};

static char *ml_path, *work, *dump_path;

/* quotes an argument for spawnv, which joins them with spaces */
static char *quoted(const char *s)
{
    return strchr(s, ' ') ? format("\"%s\"", s) : xstrdup(s);
}

/* runs ML on the text, its output in a file of its own; whether it made the object */
static int run_ml(const char *source, const char *object, const char *printed)
{
    char *argv[8];
    int saved_out, saved_err, fd, status;
    FILE *test;
    argv[0] = quoted(ml_path);
    argv[1] = "/nologo";
    argv[2] = "/c";
    argv[3] = "/coff";
    argv[4] = "/Cp";
    argv[5] = quoted(format("/Fo%s", object));
    argv[6] = quoted(source);
    argv[7] = NULL;
    remove(object);
    fflush(stdout);
    fflush(stderr);
    fd = _open(printed, _O_WRONLY | _O_CREAT | _O_TRUNC | _O_TEXT, 0666);
    if (fd < 0)
        die("can't write %s", printed);
    saved_out = _dup(1);
    saved_err = _dup(2);
    _dup2(fd, 1);
    _dup2(fd, 2);
    status = _spawnv(_P_WAIT, ml_path, argv);
    _dup2(saved_out, 1);
    _dup2(saved_err, 2);
    _close(saved_out);
    _close(saved_err);
    _close(fd);
    if (status == -1)
        die("can't run %s", ml_path);
    test = fopen(object, "rb");
    if (test)
        fclose(test);
    return status == 0 && test != NULL;
}

/* the object's bytes from one offset to another, placed at an address, with its branches out resolved */
static int resolved(const Object *o, const Section *s, u32 low, u32 high, u32 address, Bytes *out, char *why)
{
    int r;
    long base = out->size;
    bytes_add(out, s->data + low, high - low);
    for (r = 0; r < s->relocation_count; r++) {
        const byte *rel = s->relocations + r * 10;
        u32 offset = get32(rel), index = get32(rel + 4), kind = get16(rel + 8), at;
        const char *name;
        if (offset < low || offset >= high)
            continue;
        name = index < (u32)o->symbol_count && o->symbols[index].name ? o->symbols[index].name : "?";
        if (kind != REL32 || name[0] != 'X') {
            sprintf(why, "ML's object refers to %s with a relocation of type %lu", name, kind);
            return 0;
        }
        {
            u32 target;
            if (!parse_hex(name + 1, &target)) {
                sprintf(why, "ML's object refers to %s", name);
                return 0;
            }
            at = offset - low;
            put32(out->data + base + at, target + get32(out->data + base + at) - (address + at + 4));
        }
    }
    return 1;
}

static long symbol_offset(const Object *o, int section, const char *name)
{
    int i;
    for (i = 0; i < o->symbol_count; i++)
        if (o->symbols[i].name && o->symbols[i].section == section && !strcmp(o->symbols[i].name, name))
            return (long)o->symbols[i].value;
    die("ML's object has no %s", name);
    return 0;
}

static void reassemble(void)
{
    char *source = join(work, "securom-pass.asm"), *object = join(work, "securom-pass.obj");
    char *printed = join(work, "securom-pass.txt");
    Object o;
    int code = -1, i, n;
    for (;;) {
        Strings body = {0}, head = {0};
        Span *spans = (Span *)xmalloc((job_count + 1) * sizeof(Span));
        int span_count = 0, found = 0;
        FILE *f;
        long size;
        char *text;
        char **lines;
        int line_count;
        externs.count = 0;
        for (i = 0; i < job_count; i++) {
            Job *j = &jobs[i];
            if (j->failed || !j->row->moved)
                continue;
            spans[span_count].start = body.count;
            masm_function(j, &body);
            spans[span_count].stop = body.count;
            spans[span_count++].job = j;
        }
        for (i = 0; i < job_count; i++) {
            Job *j = &jobs[i];
            if (j->failed || j->row->moved)
                continue;
            spans[span_count].start = body.count;
            for (n = 0; n < j->touched_count; n++) {
                strings_add(&body, format("P%lx:", (u32)j->touched[n]->address));
                strings_add(&body, masm(j->touched[n]));
                strings_add(&body, format("Q%lx:", (u32)j->touched[n]->address));
            }
            spans[span_count].stop = body.count;
            spans[span_count++].job = j;
        }
        if (!span_count)
            return;
        for (i = 0; i < 5; i++)
            strings_add(&head, (char *)ML_HEADER[i]);
        qsort(externs.items, externs.count, sizeof(char *), compare_strings);
        for (i = 0; i < externs.count; i++)
            strings_add(&head, format("extern %s:near", externs.items[i]));
        for (i = 0; i < body.count; i++) {
            size_t len = strlen(body.items[i]);
            if (len && body.items[i][len - 1] == ':') {
                char *name = xstrdup(body.items[i]);
                name[len - 1] = 0;
                strings_add(&head, format("public %s", name));
            }
        }
        strings_add(&head, ".text segment byte public use32 'CODE'");
        f = fopen(source, "wb");
        if (!f)
            die("can't write %s", source);
        for (i = 0; i < head.count; i++)
            fprintf(f, "%s\n", head.items[i]);
        for (i = 0; i < body.count; i++)
            fprintf(f, "%s\n", body.items[i]);
        fprintf(f, ".text ends\nend\n");
        fclose(f);
        if (dump_path) {
            long dumped;
            byte *data = read_file(source, &dumped);
            write_file(dump_path, data, dumped);
            free(data);
        }
        if (run_ml(source, object, printed)) {
            remove(source);
            remove(printed);
            break;
        }
        /* each error's line, in the body: the function it's in is taken out */
        text = (char *)read_file(printed, &size);
        if (!text)
            text = xstrdup("");
        lines = lines_of(text, &line_count);
        for (i = 0; i < line_count; i++) {
            char *p = strstr(lines[i], ".asm(");
            long number;
            char *after, *error;
            if (!p)
                continue;
            number = strtol(p + 5, &after, 10);
            if (after == p + 5 || strncmp(after, ") : ", 4))
                continue;
            error = after + 4;
            if (!strncmp(error, "fatal ", 6))
                error += 6;
            if (strncmp(error, "error A", 7))
                continue;
            number = number - 1 - head.count;
            for (n = 0; n < span_count; n++)
                if (spans[n].start <= number && number < spans[n].stop && !spans[n].job->failed) {
                    char *why = format("ML: %s", error + 6);
                    size_t len = strlen(why);
                    while (len && (why[len - 1] == '\r' || why[len - 1] == '\n'))
                        why[--len] = 0;
                    fail_job(spans[n].job, why);
                    found = 1;
                }
        }
        if (!found)
            die("ML assembled nothing for the SecuROM pass: %s", text);
    }
    load_object(&o, object);
    for (i = 0; i < o.section_count; i++)
        if (o.sections[i].flags & EXECUTE) {
            code = i;
            break;
        }
    if (code < 0)
        die("ML's object has no code");
    for (i = 0; i < job_count; i++) {
        Job *j = &jobs[i];
        char why[ERROR_SIZE], *name;
        if (j->failed)
            continue;
        if (j->row->moved) {
            long low, high;
            name = format("F%lx", j->at);
            low = symbol_offset(&o, code + 1, name);
            name = format("E%lx", j->at);
            high = symbol_offset(&o, code + 1, name);
            if (!resolved(&o, &o.sections[code], low, high, j->at, &j->out, why)) {
                fail_job(j, why);
                continue;
            }
            for (n = 0; n < j->items.count; n++)
                j->items.items[n].offset = symbol_offset(&o, code + 1, format("I%lx_%x", j->at, n)) - low;
            for (n = 0; n < j->items.count; n++)
                j->items.items[n].size =
                    (n + 1 < j->items.count ? j->items.items[n + 1].offset : j->out.size) - j->items.items[n].offset;
        } else {
            j->instructions = (Bytes *)xmalloc((j->touched_count + 1) * sizeof(Bytes));
            memset(j->instructions, 0, (j->touched_count + 1) * sizeof(Bytes));
            for (n = 0; n < j->touched_count; n++) {
                u32 a = (u32)j->touched[n]->address;
                long low = symbol_offset(&o, code + 1, format("P%lx", a));
                long high = symbol_offset(&o, code + 1, format("Q%lx", a));
                if (!resolved(&o, &o.sections[code], low, high, a, &j->instructions[n], why)) {
                    /* securom.py lets this one through as an exception: it stops the pass */
                    die("%s", why);
                }
            }
        }
    }
    remove(object);
}

/* the instructions of a patched function's code that its ranges touch (securom.patched_instructions) */
static int patched_instructions(Job *j, char *why)
{
    size_t k;
    int r;
    u32 decoded;
    disasm(j->code, j->size, j->at, &j->touched_all);
    decoded = j->at + j->touched_all.decoded;
    for (r = 0; r < j->patched_count; r += 2)
        if (j->patched[r + 1] > decoded) {
            sprintf(why, "%lx: a patched range is past what decodes as code, at %lx", j->at, decoded);
            return 0;
        }
    j->touched = (cs_insn **)xmalloc((j->touched_all.count + 1) * sizeof(cs_insn *));
    for (k = 0; k < j->touched_all.count; k++) {
        cs_insn *i = &j->touched_all.insns[k];
        u32 start = (u32)i->address, end = start + i->size, target;
        int touched = 0;
        for (r = 0; r < j->patched_count; r += 2)
            if (j->patched[r] < end && start < j->patched[r + 1])
                touched = 1;
        if (!touched)
            continue;
        if (branch_of(i, &target)) {
            sprintf(why, "%lx: a patched branch", start);
            return 0;
        }
        j->touched[j->touched_count++] = i;
    }
    return 1;
}

/* a patched function's code with the instructions in its ranges as ML made them (securom.rewrite_patched) */
static int rewrite_patched(Job *j, char *why)
{
    int n, r;
    j->out.size = 0;
    bytes_add(&j->out, j->code, j->size);
    for (n = 0; n < j->touched_count; n++) {
        const cs_insn *i = j->touched[n];
        u32 start = (u32)i->address, end = start + i->size, at = 0xffffffffUL;
        long offset = (long)(start - j->at);
        const Bytes *made = &j->instructions[n];
        int have = 0;
        if (is_padding(i)) {
            memset(j->out.data + offset, NOP, i->size);
            continue;
        }
        if (made->size > (long)i->size) {
            sprintf(why, "%lx: SecuROM's form is longer than cl's", start);
            return 0;
        }
        /* it starts where the crack's jmp did, or ends where cl's did if it can't, with nops round it */
        for (r = 0; r < j->patched_count; r += 2)
            if (j->patched[r] < end && start < j->patched[r + 1] && (!have || j->patched[r] < at))
                at = j->patched[r], have = 1;
        if (start > at)
            at = start;
        if (end - made->size < at)
            at = end - made->size;
        memset(j->out.data + offset, NOP, i->size);
        memcpy(j->out.data + (at - j->at), made->data, made->size);
    }
    return 1;
}

/* a moved function's slot: with the tail the table has, its bytes from asm/securom/, and nops after cl's code
 * (securom.slot_bytes); a patched one's is its code alone */
static int slot_bytes(Job *j, char *why)
{
    u32 end, low, high;
    int s, n, p;
    char *used;
    if (!j->row->moved) {
        if (j->piece_count) {
            sprintf(why, "asm/securom/ has bytes for it, and it's patched");
            return 0;
        }
        return 1;
    }
    used = (char *)xmalloc(j->piece_count + 1);
    memset(used, 0, j->piece_count + 1);
    for (s = 0; s < j->sequence_count; s++)
        if (j->sequences[s].kind == SPLICE)
            for (p = 0; p < j->piece_count; p++)
                if (j->pieces[p].offset == j->sequences[s].slot_low)
                    used[p] = 1;
    /* each spliced range is where SecuROM had it */
    for (s = 0; s < j->sequence_count; s++) {
        int placed = 0;
        if (j->sequences[s].kind != SPLICE)
            continue;
        for (n = 0; n < j->items.count; n++)
            if (j->items.items[n].sequence == s) {
                placed = j->items.items[n].offset == (long)j->sequences[s].slot_low;
                break;
            }
        if (!placed) {
            sprintf(why, "the sequence from +%lx isn't where SecuROM had it", j->sequences[s].slot_low);
            return 0;
        }
    }
    /* SecuROM's own bytes after the code go as far as cl's code did, with nops after them */
    end = (u32)j->out.size > j->size ? (u32)j->out.size : j->size;
    if (end > j->row->slot) {
        sprintf(why, "the code is %#lx bytes, and the slot %#lx", end, j->row->slot);
        return 0;
    }
    if (j->row->tail[0]) {
        const byte *data;
        char *dash = strchr(j->row->tail, '-'), copy[64];
        strncpy(copy, j->row->tail, sizeof copy - 1);
        copy[sizeof copy - 1] = 0;
        if (dash)
            copy[dash - j->row->tail] = 0;
        if (!dash || !parse_hex(copy, &low) || !parse_hex(dash + 1, &high)) {
            sprintf(why, "the tail %s isn't low-high", j->row->tail);
            return 0;
        }
        if (low != (u32)j->out.size || high != end) {
            sprintf(why, "the tail is %s, where SecuROM's code ends at +%lx and cl's at +%lx", j->row->tail,
                    (u32)j->out.size, end);
            return 0;
        }
        if (!piece(j->pieces, j->piece_count, low, high, &data, why))
            return 0;
        bytes_add(&j->out, data, high - low);
        for (p = 0; p < j->piece_count; p++)
            if (j->pieces[p].offset == low)
                used[p] = 1;
    }
    {
        int first = -1;
        for (p = 0; p < j->piece_count; p++)
            if (!used[p] && (first < 0 || j->pieces[p].offset < j->pieces[first].offset))
                first = p;
        if (first >= 0) {
            sprintf(why, "asm/securom/ has bytes at +%lx, which the table doesn't use", j->pieces[first].offset);
            return 0;
        }
    }
    bytes_fill(&j->out, NOP, (long)j->row->slot - j->out.size);
    return 1;
}

/* ---------------------------------------------------------------------------------------------------------------- */

static int compare_jobs(const void *a, const void *b)
{
    u32 x = ((const Job *)a)->original, y = ((const Job *)b)->original;
    return x < y ? -1 : x > y;
}

int main(int argc, char **argv)
{
    char *exe, *map, *root, *compact_path = NULL, why[ERROR_SIZE], digest[65], *wanted, *target;
    byte *data, *compact = NULL;
    long size, compact_size = 0, wanted_size;
    int i, failures = 0, passed = 0;
    if (argc < 4) {
        fprintf(stderr, "usage: securom.exe <exe> <map> <root> [--objects <folder>]... [--ml <ML.EXE>] "
                        "[--work <folder>] [--compact <exe>] [--dump-ml <file>]\n");
        return 2;
    }
    exe = argv[1], map = argv[2], root = argv[3];
    for (i = 4; i < argc; i++) {
        if (i + 1 >= argc)
            die("%s wants a value", argv[i]);
        if (!strcmp(argv[i], "--objects")) {
            if (folder_count == MAX_FOLDERS)
                die("too many --objects");
            folders[folder_count++] = argv[++i];
        } else if (!strcmp(argv[i], "--ml"))
            ml_path = argv[++i];
        else if (!strcmp(argv[i], "--work"))
            work = argv[++i];
        else if (!strcmp(argv[i], "--compact"))
            compact_path = argv[++i];
        else if (!strcmp(argv[i], "--dump-ml"))
            dump_path = argv[++i];
        else
            die("what's %s?", argv[i]);
    }
    if (!ml_path)
        ml_path = join(root, DEFAULT_ML);
    if (!work) {
        char *slash;
        work = xstrdup(exe);
        slash = strrchr(work, '\\');
        if (!slash)
            slash = strrchr(work, '/');
        if (slash)
            *slash = 0;
        else
            work = ".";
    }
    if (cs_open(CS_ARCH_X86, CS_MODE_32, &capstone) != CS_ERR_OK)
        die("capstone won't open");
    cs_option(capstone, CS_OPT_DETAIL, CS_OPT_ON);

    data = read_file(exe, &size);
    if (!data)
        die("can't read %s", exe);
    if (compact_path) {
        compact = read_file(compact_path, &compact_size);
        if (!compact)
            die("can't read %s", compact_path);
    }
    file_ranges(data, size);
    read_map(map);
    read_data(root);

    /* the jobs: each function the table passes, where it's linked (securom.apply) */
    jobs = (Job *)xmalloc((row_count + 1) * sizeof(Job));
    for (i = 0; i < row_count; i++) {
        Row *r = &rows[i];
        Job *j;
        long offset;
        int s;
        if (r->refused)
            continue;
        j = &jobs[job_count++];
        memset(j, 0, sizeof *j);
        j->original = j->at = r->address;
        j->row = r;
        if (!r->has_kind) {
            fail_job(j, "its row has no kind");
            continue;
        }
        if (!r->has_slot) {
            fail_job(j, "its row has no size");
            continue;
        }
        if (!linked_size(j->at, &j->size)) {
            sprintf(why, "nothing says how much of its slot at %lx is cl's code", j->at);
            fail_job(j, why);
            continue;
        }
        if (!file_offset(j->at, &offset) || offset + (long)j->size > size)
            die("%lx isn't in the file", j->at);
        j->code = data + offset;
        j->pieces = read_pieces(root, r->address, &j->piece_count, why);
        if (!j->pieces) {
            fail_job(j, why);
            continue;
        }
        j->patched = r->patched;
        j->patched_count = r->patched_count;
        if (!parse_sequences(r->sequences, &j->sequences, &j->sequence_count, why)) {
            fail_job(j, why);
            continue;
        }
        for (s = 0; s < j->sequence_count; s++)
            if (j->sequences[s].kind == SPLICE
                && !piece(j->pieces, j->piece_count, j->sequences[s].slot_low, j->sequences[s].slot_high,
                          &j->sequences[s].spliced, why)) {
                fail_job(j, why);
                break;
            }
        if (j->failed)
            continue;
        for (s = 0; s < j->sequence_count; s++)
            j->sequences[s].spliced_size = (long)(j->sequences[s].slot_high - j->sequences[s].slot_low);
        /* securom.rewrite: plan the moved ones, find the patched ones' instructions */
        if (r->moved ? !plan(j->code, j->size, j->at, j->sequences, j->sequence_count, &j->items, why)
                     : !patched_instructions(j, why))
            fail_job(j, why);
    }
    qsort(jobs, job_count, sizeof(Job), compare_jobs);
    reassemble();
    for (i = 0; i < job_count; i++) {
        Job *j = &jobs[i];
        long offset;
        if (j->failed)
            continue;
        if (!j->row->moved && !rewrite_patched(j, why)) {
            fail_job(j, why);
            continue;
        }
        if (!slot_bytes(j, why)) {
            fail_job(j, why);
            continue;
        }
        if (compact) {
            long theirs;
            int k;
            if (!file_offset(j->original, &theirs) || theirs + j->out.size > compact_size)
                die("%lx isn't in the compact exe", j->original);
            for (k = 0; k < j->out.size; k++)
                if (j->out.data[k] != compact[theirs + k])
                    break;
            if (k < j->out.size) {
                sprintf(why, "the pass's bytes differ from the compact exe's at +%#x", k);
                fail_job(j, why);
                continue;
            }
        }
        file_offset(j->at, &offset);
        memcpy(data + offset, j->out.data, j->out.size);
        passed++;
    }
    write_file(exe, data, size);
    for (i = 0; i < job_count; i++)
        if (jobs[i].failed) {
            printf("the SecuROM pass can't rewrite %lx: %s\n", jobs[i].original, jobs[i].why);
            failures++;
        }
    printf("the SecuROM pass rewrote %d of %d functions\n", passed, job_count);
    sha256_hex(data, size, digest);
    target = join(root, TARGET);
    wanted = (char *)read_file(target, &wanted_size);
    if (!wanted)
        die("can't read %s", target);
    if (strncmp(wanted, digest, 64)) {
        printf("%s isn't %s's: sha256 %s\n", exe, TARGET, digest);
        return 1;
    }
    printf("%s matches %s\n", exe, TARGET);
    cs_close(&capstone);
    return failures ? 1 : 0;
}
