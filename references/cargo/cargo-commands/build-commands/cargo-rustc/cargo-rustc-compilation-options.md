# `cargo rustc`: compilation options `--target`, `--release`, `--profile`, `--crate-type`, `--keep-going` and `--future-incompat-report`

## Compilation Options

**`--target` *tuple***

Build for the specified target architecture. Flag may be specified multiple times. The default is the host architecture. The general format of the tuple is
`<arch><sub>-<vendor>-<sys>-<abi>`.

Possible values:

- [Values of `--target`: a supported target, `"host-tuple"` or a custom specification](../cargo-clean-command.md#clean-options).

This may also be specified with the `build.target` [config value](../../../cargo-reference/configuration/config-files-and-precedence.md).

[Separate artifact directory when `--target` is given](../cargo-clean-command.md#clean-options).

**`-r`**, **`--release`**

Build optimized artifacts with the `release` profile.
See also the `--profile` option for choosing a specific profile by name.

**`--profile` *name***

Build with the given profile.

The `rustc` subcommand will treat the following named profiles with special behaviors:

- `check` - Builds in the same way as the [cargo-check(1)](../cargo-check/cargo-check-description.md) command with the `dev` profile.
- `test` - Builds in the same way as the [cargo-test(1)](../cargo-test/cargo-test-description.md) command, enabling building in test mode which will enable tests and enable the `test` cfg option. See [rustc tests](../../../../compiler/tests/test-harness-and-attributes.md) for more detail.
- `bench` - Builds in the same was as the [cargo-bench(1)](../cargo-bench/cargo-bench-description.md) command, similar to the `test` profile.

See [the reference](../../../cargo-reference/profiles/defining-and-changing-profiles.md) for more details on profiles.

**`--crate-type` *crate-type***

Build for the given crate type. This flag accepts a comma-separated list of
1 or more crate types, of which the allowed values are the same as `crate-type`
field in the manifest for configuring a Cargo target. See
[`crate-type` field](../../../cargo-reference/the-manifest-format/cargo-targets/crate-type-and-proc-macro.md#the-crate-type-field)
for possible values.

If the manifest contains a list, and `--crate-type` is provided,
the command-line argument value will override what is in the manifest.

This flag only works when building a `lib` or `example` library target.

## Miscellaneous Options

**`--keep-going`**

Build as many crates in the dependency graph as possible, rather than aborting
the build on the first one that fails to build.

For example if the current package depends on dependencies `fails` and `works`,
one of which fails to build, `cargo rustc -j1` may or may not build the
one that succeeds (depending on which one of the two builds Cargo picked to run
first), whereas `cargo rustc -j1 --keep-going` would definitely run both
builds, even if the one run first fails.

**`--future-incompat-report`**

Displays a future-incompat report for any future-incompatible warnings
produced during execution of this command

See [cargo-report(1)](../../report-commands/cargo-report-description.md)

Source: [`cargo-rustc`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-rustc.html#compilation-options).
