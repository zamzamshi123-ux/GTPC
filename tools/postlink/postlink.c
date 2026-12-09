/* The compact exe's post-link passes but the SecuROM one (#4822, form B): what no linker gives the game's exe, from
 * the data files beside it in tools/postlink/ (iat.txt, delay-names.txt and pe-header.bin, hand-kept: each says how
 * it was made), applied to LINK 7.0's link. The data folder is tools/postlink.
 *
 * usage: postlink.exe <linked.exe> <output.exe> <data folder> [/noheader]
 *
 * In order (/noheader leaves out the fourth, for a link with another layout that is compared by address:
 * check-relocation.py's moved link):
 *
 * 1. iat: the dump's IAT, tools/postlink/iat.txt's values, over the linker's. It's found from the link's own data
 *    directory (LINK always writes one; GNU ld's link, retired in #4478, didn't). Each slot that isn't the dump's
 *    value already has to be what the linker writes for the import the dump has there: its hint/name entry with the
 *    import's name, or its ordinal, so an IAT with other imports or another order is refused.
 * 2. delay names: the delay-load hint/name table's padding bytes after the odd-length names (what was in the
 *    original's linker's buffer), tools/postlink/delay-names.txt: the table is found once in the link, its padding
 *    bytes aside, and written as the dump has it.
 * 3. debug records: LINK's /DEBUG debug directory and what its entries point to (the CodeView record), zeroed, as
 *    the original's are.
 * 4. header: the game's headers, tools/postlink/pe-header.bin, over the link's (their SizeOfHeaders has to agree),
 *    and the file ends where those headers say its last section does.
 *
 * Then tools/securom.py's pass gives the compact exe (build.py, link7.py --matching, the IDE's post-build step).
 * Plain C and the C runtime's stdio: cl 13 builds it from deps/ (postlink.build_patcher, or the IDE's project). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define IAT_DIRECTORY 12
#define DEBUG_DIRECTORY 6
#define ORDINAL_FLAG 0x80000000UL
#define MAX_SLOTS 1024
#define MAX_TABLE 4096
#define PATH_SIZE 1024

typedef unsigned char byte;
typedef unsigned long u32;

struct image {
    byte *data;
    u32 size;
};

/* the dump's IAT: each slot's value, and the import it is (a name, "#ordinal", or "-" for a DLL's end) */
static u32 iat_values[MAX_SLOTS];
static char *iat_imports[MAX_SLOTS];
static int iat_slots;

/* the dump's delay-load hint/name table, and which of its bytes are padding the linker doesn't set */
static byte delay_table[MAX_TABLE];
static byte delay_pad[MAX_TABLE];
static int delay_size;

static void fail(const char *what, const char *detail)
{
    fprintf(stderr, "postlink: %s%s\n", what, detail ? detail : "");
    exit(1);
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

static void read_file(const char *path, struct image *out)
{
    FILE *f = fopen(path, "rb");
    long size;
    if (!f)
        fail("can't open ", path);
    fseek(f, 0, SEEK_END);
    size = ftell(f);
    fseek(f, 0, SEEK_SET);
    out->data = (byte *)malloc(size ? size : 1);
    if (!out->data || fread(out->data, 1, size, f) != (size_t)size)
        fail("can't read ", path);
    out->size = (u32)size;
    fclose(f);
}

static void write_file(const char *path, const struct image *image)
{
    FILE *f = fopen(path, "wb");
    if (!f || fwrite(image->data, 1, image->size, f) != image->size || fclose(f))
        fail("can't write ", path);
}

/* where an image's headers are: the PE signature, the optional header, the section table and its count */
static u32 pe_offset(const struct image *image)
{
    u32 pe;
    if (image->size < 0x40)
        fail("not an executable", NULL);
    pe = get32(image->data + 0x3c);
    if (pe + 24 + 96 + 8 * 16 > image->size || memcmp(image->data + pe, "PE\0\0", 4))
        fail("not a PE executable", NULL);
    return pe;
}

static u32 optional_header(const struct image *image)
{
    return pe_offset(image) + 24;
}

static u32 section_table(const struct image *image)
{
    u32 pe = pe_offset(image);
    return pe + 24 + get16(image->data + pe + 20);
}

static u32 section_count(const struct image *image)
{
    return get16(image->data + pe_offset(image) + 6);
}

/* the file offset of an RVA the file has bytes for, and how many bytes from there are in its
 * section; 0 bytes where none has it */
static u32 file_offset(const struct image *image, u32 rva, u32 *left)
{
    u32 table = section_table(image), count = section_count(image), i;
    for (i = 0; i < count; i++) {
        const byte *section = image->data + table + i * 40;
        u32 virtual_size = get32(section + 8), address = get32(section + 12);
        u32 raw_size = get32(section + 16), raw = get32(section + 20);
        u32 size = virtual_size && virtual_size < raw_size ? virtual_size : raw_size;
        if (address <= rva && rva < address + size && raw + rva - address < image->size) {
            *left = address + size - rva;
            if (raw + rva - address + *left > image->size)
                *left = image->size - (raw + rva - address);
            return raw + rva - address;
        }
    }
    *left = 0;
    return 0;
}

static char *join(const char *folder, const char *name)
{
    static char paths[4][PATH_SIZE];
    static int next;
    char *path = paths[next++ & 3];
    if (strlen(folder) + strlen(name) + 2 > PATH_SIZE)
        fail("path too long: ", folder);
    sprintf(path, "%s/%s", folder, name);
    return path;
}

/* tools/postlink/iat.txt: "<offset> <value> <import>" per slot, in hex, offsets in order from 0 */
static void read_iat(const char *path)
{
    FILE *f = fopen(path, "r");
    char line[512], name[400];
    u32 offset, value;
    if (!f)
        fail("can't open ", path);
    while (fgets(line, sizeof line, f)) {
        if (line[0] == '#' || line[0] == '\n' || line[0] == '\r')
            continue;
        if (sscanf(line, "%lx %lx %399s", &offset, &value, name) != 3 || offset != (u32)iat_slots * 4
            || iat_slots == MAX_SLOTS)
            fail("malformed line in tools/postlink/iat.txt: ", line);
        iat_values[iat_slots] = value;
        iat_imports[iat_slots] = (char *)malloc(strlen(name) + 1);
        strcpy(iat_imports[iat_slots], name);
        iat_slots++;
    }
    fclose(f);
    if (!iat_slots)
        fail("tools/postlink/iat.txt has no slots", NULL);
}

static int hex_digit(int c)
{
    if (c >= '0' && c <= '9')
        return c - '0';
    if (c >= 'a' && c <= 'f')
        return c - 'a' + 10;
    if (c >= 'A' && c <= 'F')
        return c - 'A' + 10;
    return -1;
}

/* tools/postlink/delay-names.txt: "pad <offset>" lines, and the table's bytes in hex on the others */
static void read_delay_names(const char *path)
{
    FILE *f = fopen(path, "r");
    char line[512];
    u32 offset;
    int i;
    if (!f)
        fail("can't open ", path);
    memset(delay_pad, 0, sizeof delay_pad);
    while (fgets(line, sizeof line, f)) {
        if (line[0] == '#')
            continue;
        if (!strncmp(line, "pad ", 4)) {
            if (sscanf(line + 4, "%lx", &offset) != 1 || offset >= MAX_TABLE)
                fail("malformed line in tools/postlink/delay-names.txt: ", line);
            delay_pad[offset] = 1;
            continue;
        }
        for (i = 0; line[i]; i++) {
            int high = hex_digit(line[i]), low;
            if (high < 0)
                continue;
            low = hex_digit(line[i + 1]);
            if (low < 0 || delay_size == MAX_TABLE)
                fail("malformed line in tools/postlink/delay-names.txt: ", line);
            delay_table[delay_size++] = (byte)(high << 4 | low);
            i++;
        }
    }
    fclose(f);
    if (!delay_size)
        fail("tools/postlink/delay-names.txt has no table", NULL);
}

/* 1. the dump's IAT over the linker's, each slot checked */
static void iat(struct image *image, const struct image *header)
{
    u32 optional = optional_header(image), rva, size, at, left, i, problems = 0;
    char detail[600];
    rva = get32(image->data + optional + 96 + 8 * IAT_DIRECTORY);
    size = get32(image->data + optional + 96 + 8 * IAT_DIRECTORY + 4);
    (void)header;
    if (!rva)
        fail("the link has no IAT directory", NULL);
    /* the dump's header leaves out the last DLL's terminating zero; LINK's takes it in */
    if (size != (u32)iat_slots * 4 && size != (u32)iat_slots * 4 - 4) {
        sprintf(detail, "%#lx bytes at rva %#lx, the dump's %#lx", size, rva, (u32)iat_slots * 4);
        fail("the link's IAT is ", detail);
    }
    at = file_offset(image, rva, &left);
    if (left < (u32)iat_slots * 4)
        fail("the link's IAT isn't in the file", NULL);
    for (i = 0; i < (u32)iat_slots; i++) {
        u32 ours = get32(image->data + at + 4 * i);
        const char *wanted = iat_imports[i];
        int wrong = 0;
        if (ours == iat_values[i])
            continue;
        if (!strcmp(wanted, "-"))
            wrong = 1;
        else if (wanted[0] == '#')
            wrong = ours != (ORDINAL_FLAG | strtoul(wanted + 1, NULL, 10));
        else if (ours & ORDINAL_FLAG || !ours)
            wrong = 1;
        else {
            u32 name_left, name = file_offset(image, ours + 2, &name_left), length = (u32)strlen(wanted);
            wrong = name_left <= length || memcmp(image->data + name, wanted, length + 1);
        }
        if (wrong) {
            if (problems++ < 5)
                fprintf(stderr, "postlink: the IAT's +%lx is %#lx, not the dump's %s\n", 4 * i, ours, wanted);
        }
    }
    if (problems) {
        sprintf(detail, "%lu slots", problems);
        fail("the link's IAT isn't the dump's imports in its order: ", detail);
    }
    for (i = 0; i < (u32)iat_slots; i++)
        put32(image->data + at + 4 * i, iat_values[i]);
}

/* 2. the delay-load hint/name table's padding: the table found once, its padding bytes aside */
static void delay_names(struct image *image)
{
    u32 start, found = 0, at = 0;
    int i;
    for (start = 0; start + delay_size <= image->size; start++) {
        const byte *here = image->data + start;
        if (here[0] != delay_table[0] && !delay_pad[0])
            continue;
        for (i = 0; i < delay_size; i++)
            if (!delay_pad[i] && here[i] != delay_table[i])
                break;
        if (i == delay_size) {
            found++;
            at = start;
        }
    }
    if (found != 1) {
        char detail[64];
        sprintf(detail, "%lu times, not once", found);
        fail("the delay-load hint/name table is in the link ", detail);
    }
    memcpy(image->data + at, delay_table, delay_size);
}

/* 3. LINK's /DEBUG records zeroed: the debug directory and the records its entries point to */
static void debug_records(struct image *image)
{
    u32 optional = optional_header(image), rva, size, at, left, entry;
    rva = get32(image->data + optional + 96 + 8 * DEBUG_DIRECTORY);
    size = get32(image->data + optional + 96 + 8 * DEBUG_DIRECTORY + 4);
    if (!size)
        return;
    at = file_offset(image, rva, &left);
    if (left < size)
        fail("the debug directory isn't in the file", NULL);
    for (entry = at; entry < at + size; entry += 28) {
        u32 length = get32(image->data + entry + 16), pointer = get32(image->data + entry + 24);
        if (pointer + length > image->size || pointer + length < pointer)
            fail("a debug record is outside the file", NULL);
        memset(image->data + pointer, 0, length);
    }
    memset(image->data + at, 0, size);
}

/* 4. the game's headers, where the link's have their room; a section of the game's headers that the link has
 * elsewhere, or not at all, is said, as the result can't be the game's */
static void header(struct image *image, const struct image *game)
{
    u32 size = get32(image->data + optional_header(image) + 60);
    u32 ours = section_table(image), theirs = section_table(game), count = section_count(image), i, j, end = 0;
    if (size != game->size) {
        char detail[96];
        sprintf(detail, "%#lx, the game's headers are %#lx bytes", size, game->size);
        fail("SizeOfHeaders is ", detail);
    }
    for (i = 0; i < section_count(game); i++) {
        const byte *section = game->data + theirs + i * 40;
        for (j = 0; j < count; j++)
            if (!memcmp(image->data + ours + j * 40, section, 8))
                break;
        if (j == count)
            printf("postlink: the game's headers don't describe this link's layout: no %.8s\n", section);
        else if (get32(image->data + ours + j * 40 + 12) != get32(section + 12))
            printf("postlink: the game's headers don't describe this link's layout: %.8s at %lx, the game's at %lx\n",
                   section, get32(image->data + ours + j * 40 + 12), get32(section + 12));
    }
    memcpy(image->data, game->data, size);
    /* the file ends where the game's headers say its last section does */
    for (i = 0; i < section_count(game); i++) {
        const byte *section = game->data + theirs + i * 40;
        if (get32(section + 20) + get32(section + 16) > end)
            end = get32(section + 20) + get32(section + 16);
    }
    if (end > image->size) {
        image->data = (byte *)realloc(image->data, end);
        if (!image->data)
            fail("out of memory", NULL);
        memset(image->data + image->size, 0, end - image->size);
    }
    image->size = end;
}

int main(int argc, char **argv)
{
    struct image image, game;
    char *folder;
    int keep_header = argc == 5 && !strcmp(argv[4], "/noheader");
    if (argc != 4 && !keep_header) {
        fprintf(stderr, "usage: postlink.exe <linked.exe> <output.exe> <data folder> [/noheader]\n");
        return 2;
    }
    folder = argv[3];
    read_iat(join(folder, "iat.txt"));
    read_delay_names(join(folder, "delay-names.txt"));
    read_file(join(folder, "pe-header.bin"), &game);
    pe_offset(&game);
    read_file(argv[1], &image);
    iat(&image, &game);
    delay_names(&image);
    debug_records(&image);
    if (!keep_header)
        header(&image, &game);
    write_file(argv[2], &image);
    return 0;
}
