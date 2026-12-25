# CLI arguments: filters, `--list` and the options that select tests

## CLI arguments

The libtest harness has several command-line arguments to control its
behavior.

> Note: When running with [`cargo test`](../../cargo/cargo-commands/build-commands/cargo-test/cargo-test-description.md), the libtest CLI arguments must be
> passed after the `--` argument to differentiate between flags for Cargo and
> those for the harness. For example: `cargo test -- --no-capture`

## Filters

Positional arguments (those without a `-` prefix) are treated as filters which
will only run tests whose name matches one of those strings. The filter will
match any substring found in the full path of the test function. For example,
if the test function `it_works` is located in the module
`utils::paths::tests`, then any of the filters `works`, `path`, `utils::`, or
`utils::paths::tests::it_works` will match that test.

See [Selection options](#selection-options) for more options to control which
tests are run.

## Action options

The following options perform different actions other than running tests.

### `--list`

Prints a list of all tests and benchmarks. Does not run any of the tests.
[Filters](#filters) can be used to list only matching tests.

### `-h`, `--help`

Displays usage information and command-line options.

## Selection options

The following options change how tests are selected.

### `--test`

This is the default mode where all tests will be run as well as running all
benchmarks with only a single iteration (to ensure the benchmark works,
without taking the time to actually perform benchmarking). This can be
combined with the `--bench` flag to run both tests and perform full
benchmarking.

### `--bench`

This runs in a mode where tests are ignored, and only runs benchmarks. This
can be combined with `--test` to run both benchmarks and tests.

### `--exact`

This forces [filters](#filters) to match the full path of the test exactly.
For example, if the test `it_works` is in the module `utils::paths::tests`,
then only the string `utils::paths::tests::it_works` will match that test.

### `--skip` _FILTER_

Skips any tests whose name contains the given _FILTER_ string. This flag may
be passed multiple times.

### `--ignored`

Runs only tests that are marked with the [`ignore`
attribute](../../language/attributes/testing/the-ignore-attribute.md#the-ignore-attribute).

### `--include-ignored`

Runs both [ignored](#--ignored) and non-ignored tests.

### `--exclude-should-panic`

Excludes tests marked with the [`should_panic`
attribute](../../language/attributes/testing/the-should-panic-attribute.md#the-should_panic-attribute).

⚠️ 🚧 This option is [unstable](nightly-only-features.md#unstable-options), and requires the `-Z unstable-options` flag. See [tracking issue
#82348](https://github.com/rust-lang/rust/issues/82348) for more information.

Source: [`tests`](https://doc.rust-lang.org/1.100.1/rustc/tests/index.html#cli-arguments).
