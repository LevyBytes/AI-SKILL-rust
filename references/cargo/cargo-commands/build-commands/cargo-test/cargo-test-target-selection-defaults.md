# `cargo test`: packages with `-p` and `--workspace`, and target selection by default, through the `test` setting and with `--lib`

## Package Selection

**`-p` *spec*…**, **`--package` *spec*…**

Test only the specified packages. See [cargo-pkgid(1)](../../manifest-commands/cargo-pkgid-command.md) for the
SPEC format. This flag may be specified multiple times and supports common Unix
glob patterns like `*`, `?` and `[]`. However, to avoid your shell accidentally
expanding glob patterns before Cargo handles them, you must use single quotes or
double quotes around each pattern.

**`--workspace`**

Test all members in the workspace.

## Target Selection

When no target selection options are given, `cargo test` will build the
following targets of the selected packages:

- lib --- used to link with binaries, examples, integration tests, and doc tests
- bins (only if integration tests are built and required features are
  available)
- examples --- to ensure they compile
- lib as a unit test
- bins as unit tests
- integration tests
- doc tests for the lib target

The default behavior can be changed by setting the `test` flag for the target
in the manifest settings. Setting examples to `test = true` will build and run
the example as a test, replacing the example's `main` function with the
libtest harness. If you don't want the `main` function replaced, also include
`harness = false`, in which case the example will be built and executed as-is.

Setting targets to `test = false` will stop them from being tested by default.
Target selection options that take a target by name (such as `--example foo`)
ignore the `test` flag and will always test the given target.

Doc tests for libraries may be disabled by setting `doctest = false` for the
library in the manifest.

See [Configuring a target](../../../cargo-reference/the-manifest-format/cargo-targets/target-tables-name-path-and-edition.md)
for more information on per-target settings.

Binary targets are automatically built if there is an integration test or
benchmark being selected to test. This allows an integration
test to execute the binary to exercise and test its behavior. 
The `CARGO_BIN_EXE_<name>`
[environment variable](../../../cargo-reference/environment-variables/variables-set-for-crates.md#environment-variables-cargo-sets-for-crates)
is set when the integration test is built and run so that it can use the
[`env` macro](../../../../core/macros/env-and-option-env.md) or the 
[`var` function](../../../../std/env/var-and-var-os.md) to locate the
executable.

Passing target selection flags will test only the specified
targets. 

Note that `--bin`, `--example`, `--test` and `--bench` flags also 
support common Unix glob patterns like `*`, `?` and `[]`. However, to avoid your 
shell accidentally expanding glob patterns before Cargo handles them, you must 
use single quotes or double quotes around each glob pattern.

**`--lib`**

Test the package’s library.

Source: [`cargo-test`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-test.html#package-selection).
