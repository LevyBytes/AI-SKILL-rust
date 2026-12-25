# Working with Nix: `nix-dev-shell` and `patch-binaries-for-nix`

Several nix configurations are defined in `src/tools/nix-dev-shell`.

If you're using direnv, you can create a symbolic link to `src/tools/nix-dev-shell/envrc-flake` or `src/tools/nix-dev-shell/envrc-shell`

```bash
ln -s ./src/tools/nix-dev-shell/envrc-flake ./.envrc # Use flake
```

or

```bash
ln -s ./src/tools/nix-dev-shell/envrc-shell ./.envrc # Use nix-shell
```

If you're using the flake, make sure to also update it with the following command:

```
nix flake update --flake ./src/tools/nix-dev-shell
```

The shell creates a command named `x` that runs the `./x.py` script with all dependencies
set up correctly.

## Note

Note that when using nix on a not-NixOS distribution,
it may be necessary to set **`build.patch-binaries-for-nix = true` in `bootstrap.toml`**.
Bootstrap tries to detect whether it's running in nix and enable patching automatically,
but this detection can have false negatives.

You can also use your nix shell to manage `bootstrap.toml`:

```nix
let
  config = pkgs.writeText "rustc-config" ''
    # Your bootstrap.toml content goes here
  ''
pkgs.mkShell {
  /* ... */
  # This environment variable tells bootstrap where our bootstrap.toml is.
  RUST_BOOTSTRAP_CONFIG = config;
}
```

Source: [`suggested`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/building/suggested.md#working-with-nix).
