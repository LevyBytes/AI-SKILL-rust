# `cargo fix`: choosing packages and targets with `-p`, `--workspace`, `--lib`, `--bin`, `--example`, `--test`, `--bench` and `--all-targets`

## Package Selection

**`-p` *spec*…**, **`--package` *spec*…**

Fix only the specified packages. See [cargo-pkgid(1)](../../manifest-commands/cargo-pkgid-command.md) for the
SPEC format. This flag may be specified multiple times and supports common Unix
glob patterns like `*`, `?` and `[]`. However, to avoid your shell accidentally
expanding glob patterns before Cargo handles them, you must use single quotes or
double quotes around each pattern.

**`--workspace`**

Fix all members in the workspace.

## Target Selection

When no target selection options are given, `cargo fix` will fix all targets
(`--all-targets` implied). Binaries are skipped if they have
`required-features` that are missing.

Passing target selection flags will fix only the specified
targets. 

[Glob patterns in `--bin`, `--example`, `--test` and `--bench`, and how to quote them](../cargo-test/cargo-test-target-selection-defaults.md#target-selection).

**`--lib`**

Fix the package’s library.

**`--bin` *name*…**

Fix the specified binary. This flag may be specified multiple times
and supports common Unix glob patterns.

**`--bins`**

Fix all binary targets.

**`--example` *name*…**

Fix the specified example. This flag may be specified multiple times
and supports common Unix glob patterns.

**`--examples`**

Fix all example targets.

**`--test` *name*…**

Fix the specified integration test. This flag may be specified
multiple times and supports common Unix glob patterns.

**`--tests`**

Fix all targets that have the `test = true` manifest
flag set. By default this includes the library and binaries built as
unittests, and integration tests. Be aware that this will also build any
required dependencies, so the lib target may be built twice (once as a
unittest, and once as a dependency for binaries, integration tests, etc.).
Targets may be enabled or disabled by setting the `test` flag in the
manifest settings for the target.

**`--bench` *name*…**

Fix the specified benchmark. This flag may be specified multiple
times and supports common Unix glob patterns.

**`--benches`**

Fix all targets that have the `bench = true`
manifest flag set. By default this includes the library and binaries built
as benchmarks, and bench targets. Be aware that this will also build any
required dependencies, so the lib target may be built twice (once as a
benchmark, and once as a dependency for binaries, benchmarks, etc.).
Targets may be enabled or disabled by setting the `bench` flag in the
manifest settings for the target.

**`--all-targets`**

Fix all targets. This is equivalent to specifying `--lib --bins --tests --benches --examples`.

Source: [`cargo-fix`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-fix.html#package-selection).
