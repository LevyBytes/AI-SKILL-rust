# External tools: information about package structure from `cargo metadata`

## External tools

One of the goals of Cargo is simple integration with third-party tools, like
IDEs and other build systems. To make integration easier, Cargo has several
facilities:

* a [`cargo metadata`](../../cargo-commands/manifest-commands/cargo-metadata-command.md) command, which outputs package structure and dependencies
  information in JSON,

* a `--message-format` flag, which outputs information about a particular build,
  and

* support for custom subcommands.

## Information about package structure

You can use [`cargo metadata`](../../cargo-commands/manifest-commands/cargo-metadata-command.md) command to get information about package
structure and dependencies. See the [`cargo metadata`](../../cargo-commands/manifest-commands/cargo-metadata-command.md) documentation
for details on the format of the output.

The format is stable and versioned. When calling `cargo metadata`, you should
pass `--format-version` flag explicitly to avoid forward incompatibility
hazard.

If you are using Rust, the [cargo_metadata](https://crates.io/crates/cargo_metadata) crate can be used to parse the
output.

Source: [`external-tools`](https://doc.rust-lang.org/1.100.1/cargo/reference/external-tools.html).
