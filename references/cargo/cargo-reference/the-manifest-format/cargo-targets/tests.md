# Tests: unit tests and integration tests as targets

There are two styles of tests within a Cargo project:

* *Unit tests* which are functions marked with the [`#[test]`
  attribute](../../../../language/attributes/testing/the-test-attribute.md#the-test-attribute) located within your library or binaries (or any
  target enabled with [the `test` field](test-doctest-bench-doc-and-harness.md#the-test-field)). These tests have
  access to private APIs located within the target they are defined in.
* *Integration tests* which is a separate executable binary, also containing
  `#[test]` functions, which is linked with the project's library and has
  access to its *public* API.

Tests are run with the [`cargo test`](../../../cargo-commands/build-commands/cargo-test/cargo-test-description.md) command. By default, Cargo and `rustc`
use the [libtest harness](../../../../compiler/tests/test-harness-and-attributes.md) which is responsible for collecting functions
annotated with the [`#[test]` attribute](../../../../language/attributes/testing/the-test-attribute.md#the-test-attribute) and executing them in
parallel, reporting the success and failure of each test. See [the `harness`
field](test-doctest-bench-doc-and-harness.md#the-harness-field) if you want to use a different harness or test
strategy.

> [!NOTE]
> There is another special style of test in Cargo:
> [documentation tests](../../../../rustdoc/how-to-write-documentation/documentation-tests/writing-a-doctest.md).
> They are handled by `rustdoc` and have a slightly different execution model.
> For more information, please see [`cargo test`](../../../cargo-commands/build-commands/cargo-test/cargo-test-description.md#documentation-tests).

## Integration tests

Files located under the [`tests` directory](../../../cargo-guide/package-layout.md) are integration
tests. When you run [`cargo test`](../../../cargo-commands/build-commands/cargo-test/cargo-test-description.md), Cargo will compile each of these files as
a separate crate, and execute them.

Integration tests can use the public API of the package's library. They are
also linked with the [`[dependencies]`](../../specifying-dependencies/default-and-caret-version-requirements.md) and
[`[dev-dependencies]`](../../specifying-dependencies/development-dependencies.md) defined in `Cargo.toml`.

If you want to share code among multiple integration tests, you can place it
in a separate module such as `tests/common/mod.rs` and then put `mod common;`
in each test to import it.

Each integration test results in a separate executable binary, and [`cargo test`](../../../cargo-commands/build-commands/cargo-test/cargo-test-description.md) will run them serially. In some cases this can be inefficient, as it
can take longer to compile, and may not make full use of multiple CPUs when
running the tests. If you have a lot of integration tests, you may want to
consider creating a single integration test, and split the tests into multiple
modules. The libtest harness will automatically find all of the `#[test]`
annotated functions and run them in parallel. You can pass module names to
[`cargo test`](../../../cargo-commands/build-commands/cargo-test/cargo-test-description.md) to only run the tests within that module.

Binary targets are automatically built if there is an integration test. This
allows an integration test to execute the binary to exercise and test its
behavior. The `CARGO_BIN_EXE_<name>` [environment variable](../../environment-variables/variables-set-for-crates.md#environment-variables-cargo-sets-for-crates) is set when the
integration test is built and run so that it can use the [`env` macro](../../../../core/macros/env-and-option-env.md) or [`var` function](../../../../std/env/var-and-var-os.md)
to locate the executable.

Source: [`cargo-targets`](https://doc.rust-lang.org/1.100.1/cargo/reference/cargo-targets.html#tests).
