# Testing coverage instrumentation

[(See also the compiletest documentation for the `tests/coverage`
test suite.)](../../building-and-debugging-rustc/testing-the-compiler/compiletest/coverage-tests.md)

Coverage instrumentation in the MIR is validated by a `mir-opt` test:
[`tests/mir-opt/coverage/instrument_coverage.rs`](https://github.com/rust-lang/rust/blob/HEAD/tests/mir-opt/coverage/instrument_coverage.rs).

Coverage instrumentation in LLVM IR is validated by the [`tests/coverage`](https://github.com/rust-lang/rust/tree/HEAD/tests/coverage)
test suite in `coverage-map` mode.
These tests compile a test program to LLVM IR assembly, and then
use the [`src/tools/coverage-dump`](https://github.com/rust-lang/rust/tree/HEAD/src/tools/coverage-dump) tool to extract and pretty-print the
coverage mappings that would be embedded in the final binary.

End-to-end testing of coverage instrumentation and coverage reporting is
performed by the [`tests/coverage`](https://github.com/rust-lang/rust/tree/HEAD/tests/coverage) test suite in `coverage-run` mode,
and by the [`tests/coverage-run-rustdoc`](https://github.com/rust-lang/rust/tree/HEAD/tests/coverage-run-rustdoc) test suite.
These tests compile and run a test program with coverage
instrumentation, then use LLVM tools to convert the coverage data into a
human-readable coverage report.

> Tests in `coverage-run` mode have an implicit `//@ needs-profiler-runtime`
> directive, so they will be skipped if the profiler runtime has not been
> [enabled in `bootstrap.toml`](how-instrumentation-works.md).

Finally, the [`tests/codegen-llvm/instrument-coverage/testprog.rs`](https://github.com/rust-lang/rust/blob/HEAD/tests/codegen-llvm/instrument-coverage/testprog.rs) test compiles a simple Rust program
with `-C instrument-coverage` and compares the compiled program's LLVM IR to
expected LLVM IR instructions and structured data for a coverage-enabled
program, including various checks for Coverage Map-related metadata and the LLVM
intrinsic calls to increment the runtime counters.

Expected results for the `coverage`, `coverage-run-rustdoc`,
and `mir-opt` tests can be refreshed by running:

```shell
./x test coverage --bless
./x test coverage-run-rustdoc --bless
./x test tests/mir-opt --bless
```

Source: [`llvm-coverage-instrumentation`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/llvm-coverage-instrumentation.md#testing-coverage-instrumentation).
