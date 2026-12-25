# Manifest-commands: passing `foo.rs` or `Cargo.toml` as the command

You may pass a manifest directly to the `cargo` command, without a subcommand,
like `foo/Cargo.toml` or a single-file package like `foo.rs`.  This is mostly
intended for being put in `#!` lines.

The precedence for how to interpret `cargo <subcommand>` is

1. Built-in xor single-file packages
2. Aliases
3. External subcommands

A parameter is identified as a manifest-command if it has one of:

- Path separators
- A `.rs` extension
- The file name is `Cargo.toml`

Differences between `cargo run --manifest-path <path>` and `cargo <path>`

- `cargo <path>` runs with the config for `<path>` and not the current dir, more like `cargo install --path <path>`
- `cargo <path>` is at a verbosity level below the normal default.  Pass `-v` to get normal output.

When running a package with an embedded manifest,
[`arg0`](../../../std/os/unix/process/command-ext-trait/arg0.md) will be the scripts path.
To get the executable's path, see [`current_exe`](../../../std/env/current-exe-function.md).

Source: [`unstable`](https://doc.rust-lang.org/1.100.1/cargo/reference/unstable.html#manifest-commands).
