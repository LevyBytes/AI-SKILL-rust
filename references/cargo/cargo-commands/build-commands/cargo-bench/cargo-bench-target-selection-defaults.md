# `cargo bench`: packages with `-p` and `--workspace`, and target selection by default, through the `bench` setting and with `--lib`

## Package Selection

**`-p` *spec*…**, **`--package` *spec*…**

Benchmark only the specified packages. See [cargo-pkgid(1)](../../manifest-commands/cargo-pkgid-command.md) for the
SPEC format. This flag may be specified multiple times and supports common Unix
glob patterns like `*`, `?` and `[]`. However, to avoid your shell accidentally
expanding glob patterns before Cargo handles them, you must use single quotes or
double quotes around each pattern.

**`--workspace`**

Benchmark all members in the workspace.

## Target Selection

When no target selection options are given, `cargo bench` will build the
following targets of the selected packages:

- lib --- used to link with binaries and benchmarks
- bins (only if benchmark targets are built and required features are
  available)
- lib as a benchmark
- bins as benchmarks
- benchmark targets

The default behavior can be changed by setting the `bench` flag for the target
in the manifest settings. Setting examples to `bench = true` will build and
run the example as a benchmark, replacing the example's `main` function with
the libtest harness.

Setting targets to `bench = false` will stop them from being benchmarked by
default. Target selection options that take a target by name (such as
`--example foo`) ignore the `bench` flag and will always benchmark the given
target.

See [Configuring a target](../../../cargo-reference/the-manifest-format/cargo-targets/target-tables-name-path-and-edition.md)
for more information on per-target settings.

Binary targets are automatically built if there is an integration test or
benchmark being selected to benchmark. This allows an integration
test to execute the binary to exercise and test its behavior. 
The `CARGO_BIN_EXE_<name>`
[environment variable](../../../cargo-reference/environment-variables/variables-set-for-crates.md#environment-variables-cargo-sets-for-crates)
is set when the integration test is built and run so that it can use the
[`env` macro](../../../../core/macros/env-and-option-env.md) or the 
[`var` function](../../../../std/env/var-and-var-os.md) to locate the
executable.

Passing target selection flags will benchmark only the specified
targets. 

[Glob patterns in `--bin`, `--example`, `--test` and `--bench`, and how to quote them](../cargo-test/cargo-test-target-selection-defaults.md#target-selection).

**`--lib`**

Benchmark the package’s library.

Source: [`cargo-bench`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-bench.html#package-selection).
