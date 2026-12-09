# What a pipeline needs to run tools/build.py and tools/report.py, on the nixpkgs devenv.lock pins: keep the two in step.
#
#   nix-shell nix/ci-shell.nix --run 'python3 tools/build.py'
{ pkgs ? import (builtins.fetchTarball {
    url = "https://github.com/cachix/devenv-nixpkgs/archive/760b85220489f69855e6df78a6d1dad5873f8bf6.tar.gz";
    sha256 = "sha256-4AdYH2HoD21mys5lk9NoDcM2Z7iPeEUjxJeGE3Pw278=";
  }) { } }:

pkgs.mkShell {
  packages = with pkgs; [
    # the compiler only has to run, not draw anything
    wineWow64Packages.minimal
    (python3.withPackages (ps: with ps; [ pefile capstone ]))
    unzip
  ];
}
