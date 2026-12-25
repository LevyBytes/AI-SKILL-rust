# `cargo add`: section options `--dev`, `--build` and `--target`, and `--package`

## Section options

**`--dev`**

Add as a [development dependency](../../../cargo-reference/specifying-dependencies/development-dependencies.md).

**`--build`**

Add as a [build dependency](../../../cargo-reference/specifying-dependencies/build-dependencies.md).

**`--target` *target***

Add as a dependency to the [given target platform](../../../cargo-reference/specifying-dependencies/platform-specific-dependencies.md).

To avoid unexpected shell expansions, you may use quotes around each target, e.g., `--target 'cfg(unix)'`.

## Manifest Options

**`-p` *spec***, **`--package` *spec***

Add dependencies to only the specified package.

Source: [`cargo-add`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-add.html#section-options).
