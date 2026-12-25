# `cargo rustdoc`: choosing the package and target with `-p`, `--lib`, `--bin`, `--example`, `--test` and `--bench`

## Package Selection

[Which package is selected by default, and the `-p` flag](../../report-commands/cargo-report-future-incompatibilities-selection.md#package-selection).

**`-p` *spec***, **`--package` *spec***

The package to document. See [cargo-pkgid(1)](../../manifest-commands/cargo-pkgid-command.md) for the SPEC
format.

## Target Selection

When no target selection options are given, `cargo rustdoc` will document all
binary and library targets of the selected package. The binary will be skipped
if its name is the same as the lib target. Binaries are skipped if they have
`required-features` that are missing.

Passing target selection flags will document only the specified
targets. 

[Glob patterns in `--bin`, `--example`, `--test` and `--bench`, and how to quote them](../cargo-test/cargo-test-target-selection-defaults.md#target-selection).

**`--lib`**

Document the package’s library.

**`--bin` *name*…**

Document the specified binary. This flag may be specified multiple times
and supports common Unix glob patterns.

**`--bins`**

Document all binary targets.

**`--example` *name*…**

Document the specified example. This flag may be specified multiple times
and supports common Unix glob patterns.

**`--examples`**

Document all example targets.

**`--test` *name*…**

Document the specified integration test. This flag may be specified
multiple times and supports common Unix glob patterns.

**`--tests`**

Document all targets that have the `test = true` manifest
flag set. By default this includes the library and binaries built as
unittests, and integration tests. Be aware that this will also build any
required dependencies, so the lib target may be built twice (once as a
unittest, and once as a dependency for binaries, integration tests, etc.).
Targets may be enabled or disabled by setting the `test` flag in the
manifest settings for the target.

**`--bench` *name*…**

Document the specified benchmark. This flag may be specified multiple
times and supports common Unix glob patterns.

**`--benches`**

Document all targets that have the `bench = true`
manifest flag set. By default this includes the library and binaries built
as benchmarks, and bench targets. Be aware that this will also build any
required dependencies, so the lib target may be built twice (once as a
benchmark, and once as a dependency for binaries, benchmarks, etc.).
Targets may be enabled or disabled by setting the `bench` flag in the
manifest settings for the target.

**`--all-targets`**

Document all targets. This is equivalent to specifying `--lib --bins --tests --benches --examples`.

Source: [`cargo-rustdoc`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-rustdoc.html#package-selection).
