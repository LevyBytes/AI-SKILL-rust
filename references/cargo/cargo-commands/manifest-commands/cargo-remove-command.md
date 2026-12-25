# `cargo remove` command with `--dev`, `--build`, `--target`, `--dry-run` and `--package`

## NAME

cargo-remove --- Remove dependencies from a Cargo.toml manifest file

## SYNOPSIS

`cargo remove` [_options_] _dependency_...

## DESCRIPTION

Remove one or more dependencies from a `Cargo.toml` manifest.

## Section options

**`--dev`**

Remove as a [development dependency](../../cargo-reference/specifying-dependencies/development-dependencies.md).

**`--build`**

Remove as a [build dependency](../../cargo-reference/specifying-dependencies/build-dependencies.md).

**`--target` *target***

Remove as a dependency to the [given target platform](../../cargo-reference/specifying-dependencies/platform-specific-dependencies.md).

To avoid unexpected shell expansions, you may use quotes around each target, e.g., `--target 'cfg(unix)'`.

## Miscellaneous Options

**`--dry-run`**

Don’t actually write to the manifest.

## Package Selection

**`-p` *spec*…**, **`--package` *spec*…**

Package to remove from.

## ENVIRONMENT

See [the reference](../../cargo-reference/environment-variables/variables-cargo-reads.md) for
details on environment variables that Cargo reads.

## EXIT STATUS

* `0`: Cargo succeeded.
* `101`: Cargo failed to complete.

## EXAMPLES

1. Remove `regex` as a dependency

   ```
   cargo remove regex
   ```

2. Remove `trybuild` as a dev-dependency

   ```
   cargo remove --dev trybuild
   ```

3. Remove `nom` from the `wasm32-unknown-unknown` dependencies table

   ```
   cargo remove --target wasm32-unknown-unknown nom
   ```

## SEE ALSO

[cargo(1)](../general-commands/cargo-description.md), [cargo-add(1)](cargo-add/cargo-add-description.md)

Source: [`cargo-remove`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-remove.html).
