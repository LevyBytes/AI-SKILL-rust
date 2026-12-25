# `cargo rustdoc`: compilation options `--target`, `--release`, `--profile`, `--keep-going` and `--output-format`

## Compilation Options

**`--target` *tuple***

Document for the specified target architecture. Flag may be specified multiple times. The default is the host architecture. The general format of the tuple is
`<arch><sub>-<vendor>-<sys>-<abi>`.

Possible values:

- [Values of `--target`: a supported target, `"host-tuple"` or a custom specification](../cargo-clean-command.md#clean-options).

This may also be specified with the `build.target` [config value](../../../cargo-reference/configuration/config-files-and-precedence.md).

[Separate artifact directory when `--target` is given](../cargo-clean-command.md#clean-options).

**`-r`**, **`--release`**

Document optimized artifacts with the `release` profile.
See also the `--profile` option for choosing a specific profile by name.

**`--profile` *name***

Document with the given profile.
See [the reference](../../../cargo-reference/profiles/defining-and-changing-profiles.md) for more details on profiles.

## Miscellaneous Options

**`--keep-going`**

Build as many crates in the dependency graph as possible, rather than aborting
the build on the first one that fails to build.

For example if the current package depends on dependencies `fails` and `works`,
one of which fails to build, `cargo rustdoc -j1` may or may not build the
one that succeeds (depending on which one of the two builds Cargo picked to run
first), whereas `cargo rustdoc -j1 --keep-going` would definitely run both
builds, even if the one run first fails.

**`--output-format`**

The output type for the documentation emitted. Valid values:

- `html` (default): Emit the documentation in HTML format.
- `json`: Emit the documentation in the [experimental JSON format](https://doc.rust-lang.org/nightly/nightly-rustc/rustdoc_json_types).

This option is only available on the [nightly channel](../../../../book/appendix/stability-without-stagnation.md)
and requires the `-Z unstable-options` flag to enable.

Source: [`cargo-rustdoc`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-rustdoc.html#compilation-options).
