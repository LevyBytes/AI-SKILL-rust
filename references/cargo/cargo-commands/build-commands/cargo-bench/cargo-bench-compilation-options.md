# `cargo bench`: compilation options `--target` and `--profile`

**`--target` *tuple***

Benchmark for the specified target architecture. Flag may be specified multiple times. The default is the host architecture. The general format of the tuple is
`<arch><sub>-<vendor>-<sys>-<abi>`.

Possible values:

- [Values of `--target`: a supported target, `"host-tuple"` or a custom specification](../cargo-clean-command.md#clean-options).

This may also be specified with the `build.target` [config value](../../../cargo-reference/configuration/config-files-and-precedence.md).

[Separate artifact directory when `--target` is given](../cargo-clean-command.md#clean-options).

**`--profile` *name***

Benchmark with the given profile.
See [the reference](../../../cargo-reference/profiles/defining-and-changing-profiles.md) for more details on profiles.

Source: [`cargo-bench`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-bench.html#compilation-options).
