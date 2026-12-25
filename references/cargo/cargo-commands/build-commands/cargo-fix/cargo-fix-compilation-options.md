# `cargo fix`: compilation options `--target`, `--release`, `--profile` and `--keep-going`

## Compilation Options

**`--target` *tuple***

Fix for the specified target architecture. Flag may be specified multiple times. The default is the host architecture. The general format of the tuple is
`<arch><sub>-<vendor>-<sys>-<abi>`.

Possible values:

- [Values of `--target`: a supported target, `"host-tuple"` or a custom specification](../cargo-clean-command.md#clean-options).

This may also be specified with the `build.target` [config value](../../../cargo-reference/configuration/config-files-and-precedence.md).

[Separate artifact directory when `--target` is given](../cargo-clean-command.md#clean-options).

**`-r`**, **`--release`**

Fix optimized artifacts with the `release` profile.
See also the `--profile` option for choosing a specific profile by name.

**`--profile` *name***

Fix with the given profile.

As a special case, specifying the `test` profile will also enable checking in
test mode which will enable checking tests and enable the `test` cfg option.
See [rustc tests](../../../../compiler/tests/test-harness-and-attributes.md) for more
detail.

See [the reference](../../../cargo-reference/profiles/defining-and-changing-profiles.md) for more details on profiles.

## Miscellaneous Options

**`--keep-going`**

Build as many crates in the dependency graph as possible, rather than aborting
the build on the first one that fails to build.

For example if the current package depends on dependencies `fails` and `works`,
one of which fails to build, `cargo fix -j1` may or may not build the
one that succeeds (depending on which one of the two builds Cargo picked to run
first), whereas `cargo fix -j1 --keep-going` would definitely run both
builds, even if the one run first fails.

Source: [`cargo-fix`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-fix.html#compilation-options).
