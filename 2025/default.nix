# This year's outputs, exposed by the top-level flake as .#<year>.<attr>.
# Copy this file (and template/) into a new year folder to opt it into nix.
{ pkgs }:
let
  inherit (pkgs) lib;
  year = baseNameOf ./.;

  pythonWithPackages = pkgs.python3.withPackages (
    ps: with ps; [
      numpy
      scipy
    ]
  );

  # dayXX folders that contain an AoC.py
  days = lib.filter (
    name: builtins.match "day[0-9][0-9]" name != null && builtins.pathExists (./. + "/${name}/AoC.py")
  ) (lib.attrNames (lib.filterAttrs (_: type: type == "directory") (builtins.readDir ./.)));

  run =
    day: file:
    let
      dayPath = ./. + "/${day}";
    in
    pkgs.writeShellScriptBin day ''
      exec ${pythonWithPackages}/bin/python3 "${dayPath}/AoC.py" "${dayPath}/${file}"
    '';
in
lib.genAttrs days (day: {
  python = run day "input.txt";
  python-test = run day "test.txt";
})
// {
  inherit pythonWithPackages;

  new-day = pkgs.writeShellScriptBin "new-day" ''
    set -eu # a failed mkdir must not let cp overwrite an existing day
    cd "$(git rev-parse --show-toplevel)/${year}"
    day=$(printf "day%02d" $(( $(find . -maxdepth 1 -name 'day*' | wc -l) + 1 )))
    mkdir "$day"
    cp -r template/* "$day"
    git add "$day"
    echo "Created ${year}/$day from ${year}/template"
  '';
}
