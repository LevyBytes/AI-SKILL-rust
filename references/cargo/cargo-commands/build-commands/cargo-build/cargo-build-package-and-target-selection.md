# `cargo build`: choosing packages and targets with `-p`, `--workspace`, `--lib`, `--bin`, `--example`, `--test`, `--bench` and `--all-targets`

## Package Selection

**`-p` *spec*…**, **`--package` *spec*…**

Build only the specified packages. See [cargo-pkgid(1)](../../manifest-commands/cargo-pkgid-command.md) for the
SPEC format. This flag may be specified multiple times and supports common Unix
glob patterns like `*`, `?` and `[]`. However, to avoid your shell accidentally
expanding glob patterns before Cargo handles them, you must use single quotes or
double quotes around each pattern.

**`--workspace`**

Build all members in the workspace.

## Target Selection

When no target selection options are given, `cargo build` will build all
binary and library targets of the selected packages. Binaries are skipped if
they have `required-features` that are missing.

Binary targets are automatically built if there is an integration test or
benchmark being selected to build. This allows an integration
test to execute the binary to exercise and test its behavior. 
The `CARGO_BIN_EXE_<name>`
[environment variable](../../../cargo-reference/environment-variables/variables-set-for-crates.md#environment-variables-cargo-sets-for-crates)
is set when the integration test is built and run so that it can use the
[`env` macro](../../../../core/macros/env-and-option-env.md) or the 
[`var` function](../../../../std/env/var-and-var-os.md) to locate the
executable.

Passing target selection flags will build only the specified
targets. 

[Glob patterns in `--bin`, `--example`, `--test` and `--bench`, and how to quote them](../cargo-test/cargo-test-target-selection-defaults.md#target-selection).

**`--lib`**

Build the package’s library.

**`--bin` *name*…**

Build the specified binary. This flag may be specified multiple times
and supports common Unix glob patterns.

**`--bins`**

Build all binary targets.

**`--example` *name*…**

Build the specified example. This flag may be specified multiple times
and supports common Unix glob patterns.

**`--examples`**

Build all example targets.

**`--test` *name*…**

Build the specified integration test. This flag may be specified
multiple times and supports common Unix glob patterns.

**`--tests`**

Build all targets that have the `test = true` manifest
flag set. By default this includes the library and binaries built as
unittests, and integration tests. Be aware that this will also build any
required dependencies, so the lib target may be built twice (once as a
unittest, and once as a dependency for binaries, integration tests, etc.).
Targets may be enabled or disabled by setting the `test` flag in the
manifest settings for the target.

**`--bench` *name*…**

Build the specified benchmark. This flag may be specified multiple
times and supports common Unix glob patterns.

**`--benches`**

Build all targets that have the `bench = true`
manifest flag set. By default this includes the library and binaries built
as benchmarks, and bench targets. Be aware that this will also build any
required dependencies, so the lib target may be built twice (once as a
benchmark, and once as a dependency for binaries, benchmarks, etc.).
Targets may be enabled or disabled by setting the `bench` flag in the
manifest settings for the target.

**`--all-targets`**

Build all targets. This is equivalent to specifying `--lib --bins --tests --benches --examples`.

Source: [`cargo-build`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-build.html#package-selection).
