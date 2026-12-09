"""Library code built from the library's own source, as the original's developers built it among the game's objects:
libjpeg 6b, and RenderWare's libpng 1.0.12 and zlib 1.1.3, each from its upstream release's files, committed byte for
byte under thirdparty/<folder>/ (docs/third-party.md; tools/vendor-thirdparty.py checks them against the release).

usage: libsource.py [--check]

A row of tools/libraries/libraries.csv whose path is a folder of thirdparty/ is one of these. How it's compiled is its
canonical project's (ide/vs2025/<library>.vcxproj, #4817; matching): the Matching units are the files compiled, its
MatchingToolchain the cl (vc7, the game's, or vc6, RenderWare's), and its AdditionalOptions, PreprocessorDefinitions
and AdditionalIncludeDirectories that cl's switches (libpng's include zlib's folder), as every IDE's Matching has them.

thirdparty/patches/<folder>/ has what's ours or the game's: headers that go next to the library's files (jconfig.h,
which the library leaves to its configure) and diffs (*.patch), the game's changes and its configuration, so that
thirdparty/<folder>/ stays upstream's. A library that has them is compiled from its prepared copy,
thirdparty/prepared/<folder>/ (#4817): upstream's .c and .h files with ours added and the diffs applied (prepared()),
checked in, so that build.py and every IDE's Matching compile the same files with no tool run first. Run as a
script, this writes the copies (with a README.txt each) and removes what's left of them; --check writes nothing and
exits 1 if any isn't what it would write (tools/gen-ide.py runs both, so its --check gate covers them). A library
with no patches (zlib) is compiled from its folder of thirdparty/ as it is.

TOOL_LIBRARIES are libraries of thirdparty/ that a build tool links, not the game: capstone, the SecuROM pass's
disassembler (tools/securom/securom.c, #4822). Their prepared copies are written the same way, keeping the library's
folders (include/capstone/x86.h), with only its .c and .h files: what else it includes (capstone's .inc tables) is
compiled from thirdparty/<folder>/ as it is (tools/postlink.py's SECUROM_CL_FLAGS).

Each member link/'s response files name (jutils.obj) is its project's Matching unit of that name (jutils.c), compiled
from its folder in place. The objects are kept
under a key of everything that makes them, so that a link only compiles them the first time.
"""
import collections
import glob
import hashlib
import os
import re
import shutil
import sys
import tempfile

import vc7

ROOT = vc7.ROOT
THIRDPARTY = "thirdparty/"
PATCHES = os.path.join(ROOT, "thirdparty", "patches")
PREPARED = os.path.join(ROOT, "thirdparty", "prepared")
README = "README.txt"
OBJ = os.path.join(ROOT, "build", "obj", "libraries")
# what's read of the folder: the sources and their headers, nothing else
TAKEN = (".c", ".h")
HUNK = re.compile(r"^@@ -\d+(?:,(\d+))? \+\d+(?:,(\d+))? @@")
# folders of thirdparty/ that a tool links (postlink.py's SecuROM pass), prepared with their own folders kept
TOOL_LIBRARIES = ("capstone-5.0.9",)
LAUNCH_ATTEMPTS = 3
LAUNCH_FAILURE = "ShellExecuteEx failed"


def is_source(path):
    return path.startswith(THIRDPARTY)


def source_folder(row):
    """A library's folder of thirdparty/, or a clear stop where it isn't there."""
    path = os.path.join(ROOT, *row["path"].split("/"))
    if not os.path.isdir(path):
        sys.exit(f"{row['path']} isn't there: {row['library']}'s code is compiled from it")
    return path


def patched(row):
    """Whether the library has files of ours or diffs (thirdparty/patches/<folder>/)."""
    return os.path.isdir(os.path.join(PATCHES, os.path.basename(row["path"])))


Matching = collections.namedtuple("Matching", "toolchain flags includes folder sources")


def matching(library):
    """How the matching build compiles a library: its canonical project's Matching units (ide/vs2025/<library>.vcxproj,
    tools/project.py), as (the toolchain, cl's switches with /I of each include folder, the include folders, the one
    folder its units are in, their file names). Every unit of it has the same settings, as they're compiled at once."""
    import build

    units = [u for u in build.matching_units().values() if u.project == library and u.toolchain]
    if not units:
        sys.exit(f"ide/vs2025/{library}.vcxproj has no Matching units: the matching build compiles a library's from there")
    first = units[0]
    differing = [u.path for u in units if (u.toolchain, u.flags, u.includes) != (first.toolchain, first.flags, first.includes)]
    if differing:
        sys.exit(f"ide/vs2025/{library}.vcxproj's {differing[0]} has settings of its own, which libsource.py doesn't do")
    folders = sorted({os.path.dirname(u.path) for u in units})
    if len(folders) != 1:
        sys.exit(f"ide/vs2025/{library}.vcxproj's Matching units are in more than one folder: {', '.join(folders)}")
    flags = first.flags[len(build.BASE_FLAGS):] + ["/I" + vc7.winpath(folder) for folder in first.includes]
    return Matching(first.toolchain, flags, first.includes, os.path.join(ROOT, *folders[0].split("/")),
                    sorted(os.path.basename(u.path) for u in units))


def compiled_folder(row):
    """The folder a library's files are compiled from, its canonical project's (matching): its prepared copy if it has
    patches, else its own."""
    path = matching(row["library"]).folder
    if not os.path.isdir(path):
        sys.exit(f"{os.path.relpath(path, ROOT)} isn't there: run tools/libsource.py to write it")
    return path


def files(row):
    """{name: bytes}: the library's .c and .h files as they're compiled, its compiled_folder's."""
    return read_folder(compiled_folder(row))


def read_folder(path):
    """The folder's .c and .h files, by name."""
    files = {}
    for name in sorted(os.listdir(path)):
        if name.endswith(TAKEN) and os.path.isfile(os.path.join(path, name)):
            with open(os.path.join(path, name), "rb") as f:
                files[name] = f.read()
    return files


def read_tree(path):
    """The folder's .c and .h files and those of its folders, by path from it with /."""
    files = {}
    for folder, directories, names in os.walk(path):
        directories.sort()
        for name in sorted(names):
            if name.endswith(TAKEN):
                full = os.path.join(folder, name)
                with open(full, "rb") as f:
                    files[os.path.relpath(full, path).replace(os.sep, "/")] = f.read()
    return files


def apply_patch(files, patch, name):
    """A unified diff applied to files, in place: each hunk's old lines have to be in the file exactly once."""
    lines = patch.decode().splitlines(keepends=True)
    target = None
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("+++ "):
            target = line[4:].strip().split("\t")[0].split("/", 1)[-1]
            if target not in files:
                sys.exit(f"{name} changes {target}, which the library doesn't have")
        elif line.startswith("@@"):
            counts = HUNK.match(line)
            if not counts or target is None:
                sys.exit(f"{name}: a hunk header that can't be read: {line.strip()}")
            left, right = (int(counts[k]) if counts[k] is not None else 1 for k in (1, 2))
            old, new = [], []
            i += 1
            while left or right:
                if i >= len(lines):
                    sys.exit(f"{name} ends inside a hunk")
                kind, body = lines[i][:1], lines[i][1:] if lines[i][:1] != "\n" else "\n"
                if kind in (" ", "\n"):
                    old.append(body)
                    new.append(body)
                    left, right = left - 1, right - 1
                elif kind == "-":
                    old.append(body)
                    left -= 1
                elif kind == "+":
                    new.append(body)
                    right -= 1
                elif kind != "\\":
                    sys.exit(f"{name}: a hunk line that can't be read: {lines[i].strip()}")
                i += 1
            text = files[target].decode("latin-1")
            old, new = "".join(old), "".join(new)
            # the library's files have CRLF or LF as they come
            newline = "\r\n" if "\r\n" in text else "\n"
            old, new = old.replace("\n", newline), new.replace("\n", newline)
            if text.count(old) != 1:
                sys.exit(f"{name}: a hunk for {target} isn't in it exactly once")
            files[target] = text.replace(old, new).encode("latin-1")
            continue
        i += 1


def prepared(row):
    """The library's files as they're compiled: upstream's, with ours added and the diffs applied."""
    folder = source_folder(row)
    return with_patches(read_folder(folder), os.path.basename(folder))


def prepared_tool(folder):
    """A TOOL_LIBRARIES library's files as they're compiled, by path with its folders: upstream's .c and .h files,
    with ours added at its top and the diffs applied."""
    path = os.path.join(ROOT, "thirdparty", folder)
    if not os.path.isdir(path):
        sys.exit(f"thirdparty/{folder} isn't there: the SecuROM pass's tool is compiled from it")
    return with_patches(read_tree(path), folder)


def with_patches(files, folder):
    """files with thirdparty/patches/<folder>/'s headers added and its diffs applied."""
    own = os.path.join(PATCHES, folder)
    for path in sorted(glob.glob(os.path.join(own, "*.h"))):
        with open(path, "rb") as f:
            files[os.path.basename(path)] = f.read()
    for path in sorted(glob.glob(os.path.join(own, "*.patch"))):
        with open(path, "rb") as f:
            apply_patch(files, f.read(), os.path.relpath(path, ROOT))
    return files


def objects(row, wanted):
    """Compiles the objects wanted names (jutils.obj from jutils.c) as the library's canonical project has them
    (matching), gives {member: object's bytes}."""
    settings = matching(row["library"])
    folder = settings.folder
    found_files = read_folder(folder)
    keyed = dict(found_files)
    for include in settings.includes:
        for name, data in read_folder(include).items():
            if name.endswith(".h"):
                keyed[f"{os.path.relpath(include, ROOT)}/{name}"] = data
    flags, toolchain = settings.flags, settings.toolchain
    sources = sorted(source_name(member) for member in wanted)
    missing = [name for name in sources if name not in found_files]
    if missing:
        sys.exit(f"{row['library']} has no source {missing[0]} in {os.path.relpath(folder, ROOT)}")
    unlisted = [name for name in sources if name not in settings.sources]
    if unlisted:
        sys.exit(f"link/'s response files name {row['library']}'s {obj_name(unlisted[0])}, but "
                 f"ide/vs2025/{row['library']}.vcxproj has no Matching unit {unlisted[0]}")
    key = hashlib.sha256()
    key.update(os.path.basename(toolchain).encode() + b"\0" + " ".join(flags).encode() + b"\0" + " ".join(sources).encode()
               + b"\0" + folder.encode() + b"\0")
    for name in sorted(keyed):
        key.update(name.encode() + b"\0" + hashlib.sha256(keyed[name]).digest())
    output = os.path.join(OBJ, row["library"], "compiled-" + key.hexdigest()[:16])
    if not all(os.path.exists(os.path.join(output, member)) for member in wanted):
        compile_all(folder, sources, flags, output, toolchain)
    found = {}
    for member in wanted:
        with open(os.path.join(output, member), "rb") as f:
            found[member] = f.read()
    return found


def source_name(member):
    return member.rsplit(".", 1)[0] + ".c"


def obj_name(source):
    return source.rsplit(".", 1)[0] + ".obj"


def compile_all(source, wanted, flags, folder, toolchain=vc7.VC7):
    """Compiles source's files wanted names in place, into a folder of its own that only then gets the final name, as
    other links may be reading it."""
    os.makedirs(os.path.dirname(folder), exist_ok=True)
    work = tempfile.mkdtemp(prefix=os.path.basename(folder) + ".", dir=os.path.dirname(folder))
    try:
        output = os.path.join(work, "objects")
        os.makedirs(output)
        for _ in range(LAUNCH_ATTEMPTS):
            result = vc7.run("CL.EXE", ["/nologo", "/c"] + flags + [vc7.winpath(os.path.join(source, name)) for name in wanted],
                             output, toolchain)
            if LAUNCH_FAILURE not in result.stdout + result.stderr:
                break
        failed = [name for name in wanted if not os.path.exists(os.path.join(output, obj_name(name)))]
        if result.returncode or failed:
            print(result.stdout[-3000:] + result.stderr[-1000:], end="")
            sys.exit(f"{failed[0] if failed else 'the library'} didn't compile")
        try:
            os.replace(output, folder)
        except OSError:
            # another link made it first, from the same key
            if not os.path.isdir(folder):
                raise
    finally:
        shutil.rmtree(work, ignore_errors=True)


def readme(folder, compiled="the game's build compiles it (tools/build.py, and every IDE's Matching configuration)"):
    """A prepared copy's README.txt."""
    return (f"{folder} as {compiled}:\r\n"
            f"thirdparty/{folder} with thirdparty/patches/{folder} applied, written by tools/libsource.py\r\n"
            "(prepared()). Don't edit these files: change the patches and run tools/gen-ide.py (or libsource.py).\r\n"
            ).encode()


def copies():
    """{path from the root, with /: bytes}: every patched library's prepared copy, thirdparty/prepared/<folder>/."""
    import libraries

    written = {}
    for row in libraries.libraries().values():
        if is_source(row["path"]) and patched(row):
            folder = os.path.basename(row["path"])
            for name, data in prepared(row).items():
                written[f"thirdparty/prepared/{folder}/{name}"] = data
            written[f"thirdparty/prepared/{folder}/{README}"] = readme(folder)
    for folder in TOOL_LIBRARIES:
        for name, data in prepared_tool(folder).items():
            written[f"thirdparty/prepared/{folder}/{name}"] = data
        written[f"thirdparty/prepared/{folder}/{README}"] = readme(
            folder, "the SecuROM pass's tool links it (tools/securom/securom.c: build.py and every IDE's Matching)")
    return written


def write_copies(check):
    """Writes the prepared copies (check: only compares them), removing files of thirdparty/prepared/ that aren't
    written any more. Gives the stale ones' paths."""
    stale = []
    expected = set()
    for name, data in copies().items():
        path = os.path.join(ROOT, *name.split("/"))
        expected.add(os.path.normcase(os.path.normpath(path)))
        if os.path.exists(path):
            with open(path, "rb") as f:
                if f.read() == data:
                    continue
        stale.append(name)
        if not check:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "wb") as f:
                f.write(data)
    for folder, _, names in os.walk(PREPARED):
        for name in names:
            path = os.path.join(folder, name)
            if os.path.normcase(os.path.normpath(path)) not in expected:
                stale.append(os.path.relpath(path, ROOT).replace(os.sep, "/") + " (not written any more)")
                if not check:
                    os.remove(path)
    return stale


def main():
    check = "--check" in sys.argv[1:]
    stale = write_copies(check)
    if check:
        for name in stale:
            print(f"{name} isn't what tools/libsource.py writes: run it again")
        sys.exit(1 if stale else 0)
    print(f"wrote {len(stale)} files" if stale else "thirdparty/prepared/ is up to date")


if __name__ == "__main__":
    main()
