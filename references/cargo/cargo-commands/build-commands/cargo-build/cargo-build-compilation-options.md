# `cargo build`: compilation options `--target`, `--release`, `--profile`, `--artifact-dir`, `--keep-going` and `--future-incompat-report`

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
See [the reference](../../../cargo-reference/profiles/defining-and-changing-profiles.md) for more details on profiles.

## Miscellaneous Options

**`--keep-going`**

Build as many crates in the dependency graph as possible, rather than aborting
the build on the first one that fails to build.

For example if the current package depends on dependencies `fails` and `works`,
one of which fails to build, `cargo build -j1` may or may not build the
one that succeeds (depending on which one of the two builds Cargo picked to run
first), whereas `cargo build -j1 --keep-going` would definitely run both
builds, even if the one run first fails.

**`--future-incompat-report`**

Displays a future-incompat report for any future-incompatible warnings
produced during execution of this command

See [cargo-report(1)](../../report-commands/cargo-report-description.md)

## Output Options

**`--artifact-dir` *directory***

Copy final artifacts to this directory.

This option is unstable and available only on the
[nightly channel](../../../../book/appendix/stability-without-stagnation.md)
and requires the `-Z unstable-options` flag to enable.
See [https://github.com/rust-lang/cargo/issues/6790](https://github.com/rust-lang/cargo/issues/6790) for more information.

Source: [`cargo-build`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-build.html#compilation-options).
