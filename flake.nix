{
  description = "My Advent of Code solutions, all years";

  inputs = {
    nixpkgs.url = "github:nixos/nixpkgs?ref=nixos-unstable";
  };

  outputs =
    { self, nixpkgs }:
    let
      inherit (nixpkgs) lib;
      forAllSystems = lib.genAttrs [
        "x86_64-linux"
        "aarch64-linux"
        "aarch64-darwin"
      ];

      # A year opts into nix by having a <year>/default.nix; older years don't.
      years = lib.filter (year: builtins.pathExists (./. + "/${year}/default.nix")) (
        lib.attrNames (lib.filterAttrs (_: type: type == "directory") (builtins.readDir ./.))
      );

      # { "2025".day01.python = drv; } -> { "2025-day01-python" = drv; }
      flatten =
        prefix:
        lib.concatMapAttrs (
          name: value:
          if lib.isDerivation value then
            { "${prefix}${name}" = value; }
          else
            flatten "${prefix}${name}-" value
        );
    in
    {
      # nix run .#2025.day01.python
      legacyPackages = forAllSystems (
        system:
        lib.genAttrs years (year: import (./. + "/${year}") { pkgs = nixpkgs.legacyPackages.${system}; })
      );

      # nix run .#2025-day01-python (and what `nix flake show` lists)
      packages = forAllSystems (system: flatten "" self.legacyPackages.${system});

      # nix develop (newest year) or nix develop .#2025
      devShells = forAllSystems (
        system:
        let
          shells = lib.genAttrs years (
            year:
            nixpkgs.legacyPackages.${system}.mkShell {
              packages = [ self.legacyPackages.${system}.${year}.pythonWithPackages ];
            }
          );
        in
        shells // { default = shells.${lib.last years}; }
      );

      formatter = forAllSystems (system: nixpkgs.legacyPackages.${system}.nixfmt-rfc-style);
    };
}
