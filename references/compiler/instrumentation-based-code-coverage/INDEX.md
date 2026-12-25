# Instrumentation-based Code Coverage

- Open when asking what the compiler inserts into an instrumented binary, when `.profraw` files are written, or which Clang and LLVM documents describe the format. [Instrumentation-based Code Coverage: Introduction and how it works](how-coverage-works.md).
- Open when a self-built compiler reports that the profiler runtime is missing, or when reports show mangled names. [Enable coverage profiling in the Rust compiler: the profiler runtime and `rustfilt`](profiler-runtime-and-demangler.md).
- Open when building a crate with `RUSTFLAGS="-C instrument-coverage"`, or limiting instrumentation to some crates. [Compiling with coverage enabled](compiling-with-coverage-enabled.md).
- Open when choosing the name and folder of `.profraw` files with `LLVM_PROFILE_FILE` and its `%p` and `%m` patterns. [Running the instrumented binary to generate raw coverage profiling data](running-the-instrumented-binary.md).
- Open when raw profiles must be merged with `llvm-profdata` and shown with `llvm-cov`, or when a report's region and line numbers need explaining. [Installing LLVM coverage tools, creating coverage reports and interpreting them](creating-and-reading-coverage-reports.md).
- Open when finding out how much code a crate's tests run, and passing all test binaries to `llvm-cov`. [Test coverage with `cargo test`](test-coverage.md).
- Open when `rustdoc` examples should count, which needs persisted doctest binaries. [Including doc tests in coverage](including-doc-tests.md).
- Open when choosing a value such as `yes`, `no` or `all`, or looking for branch coverage. [`-C instrument-coverage=<options>` and `-Z coverage-options=<options>`](instrument-coverage-options.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
