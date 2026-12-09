#!/usr/bin/env bash
# Unpacks what tools/fetch-deps.sh downloaded, in place, and checks the base executable.
set -euo pipefail
cd "$(dirname "$0")/.."

# what it runs, each with the package that has it: devenv has them all (README.md, "Getting started")
missing=""
for tool in "unzip:unzip" "7zz:7zip (7-Zip 21 or later; MSYS2's 7z.exe copied as 7zz.exe)" "msiextract:msitools" "msiinfo:msitools" \
  "sha256sum:coreutils"; do
  command -v "${tool%%:*}" >/dev/null || missing="$missing\n  ${tool%%:*}, from ${tool#*:}"
done
# python3, or python where python3 is Windows' Store stub or isn't there (Debian has no python)
PYTHON=""
for candidate in python3 python; do
  if "$candidate" -c "" 2>/dev/null; then PYTHON=$candidate; break; fi
done
[ -n "$PYTHON" ] || missing="$missing\n  python3, from Python 3.8 or later"
if [ -n "$missing" ]; then
  echo -e "extract-deps.sh needs these on the PATH:$missing" >&2
  exit 1
fi

# the compact exe, if you put yours there (README.md, "Game files"): the build doesn't need it
if [ -f deps/compact/gta_sa_compact.exe ]; then
  echo "23343eaae1b8ec1091477333cd21c0f59ffcb25fc0e617403c89406379362419  deps/compact/gta_sa_compact.exe" | sha256sum -c
fi

unzip -q -o deps/rw36/RW36.zip -d deps/rw36

# only the C/C++ toolchain, setup isn't needed
vs="PROGRAM FILES/MICROSOFT VISUAL STUDIO .NET"
7zz x -y -bso0 -bsp0 -odeps/vsnet2002/image deps/vsnet2002/en_vs.net_pro_full.exe \
  "$vs/VC7/BIN/*" "$vs/VC7/INCLUDE/*" "$vs/VC7/LIB/*" "$vs/VC7/PLATFORMSDK/*" "$vs/COMMON7/IDE/MSPDB70.DLL" "$vs/COMMON7/IDE/MSOBJ10.DLL"
7zz e -y -bso0 -bsp0 -odeps/vsnet2002/image/runtime deps/vsnet2002/en_vs.net_pro_full.exe "WIN/SYSTEM/MSVCR70.DLL" "WIN/SYSTEM/MSVCP70.DLL"
bin="deps/vsnet2002/image/$vs/VC7/BIN"
# LINK's /DEBUG needs MSOBJ10.DLL as well as MSPDB70.DLL (link7.py links with it, as the original was)
cp -f deps/vsnet2002/image/runtime/*.DLL "deps/vsnet2002/image/$vs/COMMON7/IDE/MSPDB70.DLL" \
  "deps/vsnet2002/image/$vs/COMMON7/IDE/MSOBJ10.DLL" "$bin/"

7zz e -y -bso0 -bsp0 -odeps/vsnet2002/image/msi deps/vsnet2002/en_vs.net_pro_full.exe VS_SETUP.MSI
"$PYTHON" tools/extract-psdk.py deps/vsnet2002/image/msi/VS_SETUP.MSI "deps/vsnet2002/image/$vs/VC7/PLATFORMSDK"

# ML can't assemble several files from a path with spaces
rm -rf deps/vc7
mv -f -T "deps/vsnet2002/image/$vs/VC7" deps/vc7
# the LIBCMT LINK links the game with: deps' with mbtoupr.obj's .text 4-aligned, as the original's (#4818)
"$PYTHON" tools/crt-library.py

# dx90bsdk.exe wraps dx9bsdk.exe, a self-extracting zip
7zz e -y -bso0 -bsp0 -odeps/dx90bsdk/x deps/dx90bsdk/dx90bsdk.exe
7zz x -y -bso0 -bsp0 -odeps/dx90bsdk/sdk deps/dx90bsdk/x/dx9bsdk.exe "Include/*" "Lib/*"

unzip -q -o deps/qt6sdk/QT6SDK_Win.zip -d deps/qt6sdk
# the IDE projects' Normal x64 (#4835): the D3DX package (a NuGet package is a zip), only x64's d3dx9.lib and
# d3dx9_43.dll, with the package's licence and notice beside them in build/
rm -rf deps/dxsdk-d3dx/build
unzip -q -o deps/dxsdk-d3dx/microsoft.dxsdk.d3dx.9.29.952.8.nupkg build/native/release/lib/x64/d3dx9.lib \
  build/native/release/bin/x64/D3DX9_43.dll LICENSE.txt NOTICE.md -d deps/dxsdk-d3dx
mv -f deps/dxsdk-d3dx/LICENSE.txt deps/dxsdk-d3dx/NOTICE.md deps/dxsdk-d3dx/build/
# the IDE projects' Normal (vs2025, #4835): OpenAL Soft's headers, import libraries and DLLs, Win32's and x64's, with its
# licences, in build/; soft_oal.dll goes next to the exe as OpenAL32.dll (its readme.txt), so it's renamed here
rm -rf deps/openal-soft/build deps/openal-soft/x
unzip -q -o deps/openal-soft/openal-soft-1.25.2-bin.zip "openal-soft-1.25.2-bin/include/AL/*" \
  "openal-soft-1.25.2-bin/libs/*/OpenAL32.lib" "openal-soft-1.25.2-bin/bin/*/soft_oal.dll" \
  openal-soft-1.25.2-bin/COPYING openal-soft-1.25.2-bin/LICENSE-pffft openal-soft-1.25.2-bin/readme.txt -d deps/openal-soft/x
mv -f -T deps/openal-soft/x/openal-soft-1.25.2-bin deps/openal-soft/build
rmdir deps/openal-soft/x
for platform in Win32 Win64; do
  mv -f "deps/openal-soft/build/bin/$platform/soft_oal.dll" "deps/openal-soft/build/bin/$platform/OpenAL32.dll"
done
# and Normal|x64's FFmpeg: the four libraries the user tracks' decoder calls (avformat, avcodec, avutil, swresample),
# their headers, import libraries and DLLs, with the build's licence, in build/
rm -rf deps/ffmpeg-win64/build deps/ffmpeg-win64/x
ffmpeg=ffmpeg-n8.1.4-win64-lgpl-shared-8.1
unzip -q -o "deps/ffmpeg-win64/$ffmpeg.zip" "$ffmpeg/include/libavformat/*" "$ffmpeg/include/libavcodec/*" \
  "$ffmpeg/include/libavutil/*" "$ffmpeg/include/libswresample/*" "$ffmpeg/lib/avformat.lib" "$ffmpeg/lib/avcodec.lib" \
  "$ffmpeg/lib/avutil.lib" "$ffmpeg/lib/swresample.lib" "$ffmpeg/bin/avformat-62.dll" "$ffmpeg/bin/avcodec-62.dll" \
  "$ffmpeg/bin/avutil-60.dll" "$ffmpeg/bin/swresample-6.dll" "$ffmpeg/LICENSE.txt" -d deps/ffmpeg-win64/x
mv -f -T "deps/ffmpeg-win64/x/$ffmpeg" deps/ffmpeg-win64/build
rmdir deps/ffmpeg-win64/x
# its one folder is oggvorbis-win32sdk-1.0.1/
unzip -q -o deps/oggvorbis-win32sdk-1.0.1/OggVorbis-win32sdk-1.0.1.zip -d deps

# VC6 SP5 with the Processor Pack, RenderWare's compiler: no setup either, just the five files cl needs
mkdir -p deps/vc6/BIN deps/vc6/image
7zz e -y -bso0 -bsp0 -odeps/vc6/image deps/vc6/VCP600ENU1.7z "*/image/VCP600ENU1.mdf"
"$PYTHON" tools/mdf-to-iso.py deps/vc6/image/VCP600ENU1.mdf deps/vc6/image/VCP600ENU1.iso
7zz e -y -bso0 -bsp0 -odeps/vc6/BIN deps/vc6/image/VCP600ENU1.iso COMMON/MSDEV98/BIN/MSPDB60.DLL
# SP5's cabinets are one set, each naming the next as Vs6sp5<n>.cab
7zz e -y -bso0 -bsp0 -odeps/vc6/image/sp5 deps/vc6/vs6sp5.exe "VS6sp5*.cab"
for cab in deps/vc6/image/sp5/VS6sp5*.cab; do mv -f "$cab" "deps/vc6/image/sp5/Vs6${cab##*/VS6}"; done
7zz e -y -bso0 -bsp0 -odeps/vc6/image/bin deps/vc6/image/sp5/Vs6sp51.cab vc98/bin/cl.exe vc98/bin/c1.dll vc98/bin/c1xx.dll
7zz e -y -bso0 -bsp0 -odeps/vc6/image/bin deps/vc6/vcpp5.exe c2.dll
for file in cl.exe c1.dll c1xx.dll c2.dll; do mv -f "deps/vc6/image/bin/$file" "deps/vc6/BIN/${file^^}"; done
sha256sum -c <<'SUMS'
1bf99f206271ecdbd13da2829192ea2c02e2a44c740b8d72935d5d9cb753b156  deps/vc6/BIN/CL.EXE
0792033fc3d2fec262ff95478c6a9e70a06e836ed55f0a9710200fa06c204754  deps/vc6/BIN/C1.DLL
f014b3bee650224adf6cb44e51f0eeac5abbf5da666fa299d5250b2f3d1937c6  deps/vc6/BIN/C1XX.DLL
6c8e3988a5ccd69a9f9829b5c7512848d71c018b8d24be3928d7b00b5f79f231  deps/vc6/BIN/C2.DLL
7c90b80d42914562332e28c253415e72a80c6651003d08a9ffdc4ba6e27fc37c  deps/vc6/BIN/MSPDB60.DLL
SUMS
rm -rf deps/vc6/image

# VC10 is only for tools/dual.py, and isn't downloaded either: it's the VC folder's bin/, include/ and lib/ of Visual
# C++ 2010 Express RTM (https://archive.org/details/vs-2010-express-1, VS2010Express1.iso, sha256
# a9d5dcdf55e539a06547a8ebbc63d55dc167113e09ee9e42096ab9098313039b), with SP1's files over them (the SP1 DVD,
# https://archive.org/details/mu_visual_studio_2010_sp1_x86_dvd_651704, sha256
# fce24f0e3f95fdeb54b806be3266f3b61a1e6b5b78c7e6c13c36fc1a6f5ba0ad), and SP1's msvcr100.dll and msvcp100.dll in bin/.
# docs/steam.md lists what SP1 replaces. The deps zip has it ready
if [ -f deps/vc10/bin/cl.exe ]; then
  echo "e4208d3e6a09087ad673cb061559f6f16259218fe9d88f6617fdf33f28c594fb  deps/vc10/bin/cl.exe" | sha256sum -c
else
  echo "no deps/vc10: dual.py can't compare against the Steam exe, which nothing else needs"
fi

# the IDA database isn't downloaded: extract it to deps/ida-android by hand
if [ -f deps/ida-android/gta_sa_ifarbod_compact.i64 ]; then
  "$PYTHON" tools/idb-dump.py deps/ida-android/gta_sa_ifarbod_compact.i64 deps/ida-android
fi

# the Windows Media Format 9 Series SDK: a self-extracting cabinet holding an MSI; only its include and lib folders,
# nothing is installed or run
7zz e -y -bso0 -bsp0 -odeps/wmfsdk9/x deps/wmfsdk9/WMFormatSDK.exe WMFormatSDK.msi
rm -rf deps/wmfsdk9/msi && mkdir -p deps/wmfsdk9/msi
(cd deps/wmfsdk9/msi && msiextract ../x/WMFormatSDK.msi >/dev/null)
rm -rf deps/wmfsdk9/sdk && mkdir -p deps/wmfsdk9/sdk
cp -r deps/wmfsdk9/msi/WMSDK/WMFSDK9/include deps/wmfsdk9/msi/WMSDK/WMFSDK9/lib deps/wmfsdk9/msi/WMSDK/WMFSDK9/WMFormatSDK_eula.txt deps/wmfsdk9/sdk/
