# Profile selection: which profile each command uses

The profile used depends on the command, the command-line flags like
`--release` or `--profile`, and the package (in the case of
[overrides](overrides.md)). The default profile if none is specified is:

| Command | Default Profile |
|---------|-----------------|
| [`cargo run`](../../cargo-commands/build-commands/cargo-run/cargo-run-description.md), [`cargo build`](../../cargo-commands/build-commands/cargo-build/cargo-build-description.md), [`cargo check`](../../cargo-commands/build-commands/cargo-check/cargo-check-description.md), [`cargo rustc`](../../cargo-commands/build-commands/cargo-rustc/cargo-rustc-description.md) | [`dev` profile](default-settings-of-built-in-profiles.md#dev) |
| [`cargo test`](../../cargo-commands/build-commands/cargo-test/cargo-test-description.md) | [`test` profile](default-settings-of-built-in-profiles.md#test)
| [`cargo bench`](../../cargo-commands/build-commands/cargo-bench/cargo-bench-description.md) | [`bench` profile](default-settings-of-built-in-profiles.md#bench)
| [`cargo install`](../../cargo-commands/package-commands/cargo-install-description.md) | [`release` profile](default-settings-of-built-in-profiles.md#release)

You can switch to a different profile using the `--profile=NAME` option which will used the given profile.
The `--release` flag is equivalent to `--profile=release`.

The selected profile applies to all Cargo targets,
including [library](../the-manifest-format/cargo-targets/library-and-binaries.md#library),
[binary](../the-manifest-format/cargo-targets/library-and-binaries.md#binaries),
[example](../the-manifest-format/cargo-targets/examples.md),
[test](../the-manifest-format/cargo-targets/tests.md),
and [benchmark](../the-manifest-format/cargo-targets/benchmarks.md).

The profile for specific packages can be specified with
[overrides](overrides.md), described below.

Source: [`profiles`](https://doc.rust-lang.org/1.100.1/cargo/reference/profiles.html#profile-selection).
