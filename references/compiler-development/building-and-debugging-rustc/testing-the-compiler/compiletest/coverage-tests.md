# Coverage tests: `coverage-map`, `coverage-run` and `coverage-run-rustdoc`

The tests in [`tests/coverage`](https://github.com/rust-lang/rust/tree/HEAD/tests/coverage) are shared by multiple test modes that test
coverage instrumentation in different ways.
Running the `coverage` test suite
will automatically run each test in all of the different coverage modes.

Each mode also has an alias to run the coverage tests in just that mode:

```bash
./x test coverage # runs all of tests/coverage in all coverage modes
./x test tests/coverage # same as above

./x test tests/coverage/if.rs # runs the specified test in all coverage modes

./x test coverage-map # runs all of tests/coverage in "coverage-map" mode only
./x test coverage-run # runs all of tests/coverage in "coverage-run" mode only

./x test coverage-map -- tests/coverage/if.rs # runs the specified test in "coverage-map" mode only
```

If a particular test should not be run in one of the coverage test modes for some reason,
use the `//@ ignore-coverage-map` or `//@ ignore-coverage-run` directives.

## `coverage-map` suite

In `coverage-map` mode, these tests verify the mappings between source code
regions and coverage counters that are emitted by LLVM.
They compile the test with `--emit llvm-ir`, then use a custom tool ([`src/tools/coverage-dump`](https://github.com/rust-lang/rust/tree/HEAD/src/tools/coverage-dump)) to
extract and pretty-print the coverage mappings embedded in the IR.
These tests don't require the profiler runtime,
so they run in PR CI jobs and are easy to run/bless locally.

These coverage map tests can be sensitive to changes in MIR lowering or MIR optimizations,
producing mappings that are different but produce identical coverage reports.

As a rule of thumb, any PR that doesn't change coverage-specific code should
**feel free to re-bless** the `coverage-map` tests as necessary, without
worrying about the actual changes, as long as the `coverage-run` tests still pass.

## `coverage-run` suite

In `coverage-run` mode, these tests perform an end-to-end test of coverage reporting.
They compile a test program with coverage instrumentation, run that
program to produce raw coverage data,
and then use LLVM tools to process that data into a human-readable code coverage report.

Instrumented binaries need to be linked against the LLVM profiler runtime,
so `coverage-run` tests are **automatically skipped** unless the profiler runtime
is enabled in `bootstrap.toml`:

```toml
build.profiler = true
```

This also means that they typically don't run in PR CI jobs,
though they do run as part of the full set of CI jobs used for merging.

## `coverage-run-rustdoc` suite

The tests in [`tests/coverage-run-rustdoc`](https://github.com/rust-lang/rust/tree/HEAD/tests/coverage-run-rustdoc) also run instrumented doctests and
include them in the coverage report.
This avoids having to build rustdoc when only running the main `coverage` suite.

Source: [`compiletest`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/compiletest.md#coverage-tests).
