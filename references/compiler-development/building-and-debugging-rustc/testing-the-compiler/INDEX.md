# Testing the compiler

- Open when running compiler tests locally: a whole suite, one file, other compile modes, blessing output, or a remote or emulated machine. [Running tests](running-tests/INDEX.md).
- Open when a bug fix or feature needs a regression test: choosing its kind and writing a UI test step by step. [Adding new tests](adding-new-tests/INDEX.md).
- Open when writing or reviewing a compiler test that others must understand years later: its name, place, comments and stability. [Best practices for writing tests](best-practices/INDEX.md).
- Open when working with the test harness behind `tests/`: its suites, directives, revisions, auxiliary crates and compare modes. [Compiletest](compiletest/INDEX.md).
- Open when a pull request meets Rust's continuous integration: which jobs run, try builds, merges by bors, Docker images and failing special jobs. [Testing with CI](testing-with-ci/INDEX.md).
- Open when a change should be tried against real projects, or the Crater, Fuchsia or Rust for Linux build breaks. [Ecosystem testing](ecosystem-testing/INDEX.md).
- Open when a pull request fails only in the job for the GCC or Cranelift backend. [Codegen backends in CI: Cranelift, GCC and what to do about GCC failures](cranelift-and-gcc-backends-in-ci.md).
- Open when setting `rust.codegen-backends`, saving the download of GCC or running UI tests with `--test-codegen-backend`. [Testing with another codegen backend: building it, choosing `libgccjit` and running the test suites](building-and-testing-with-another-codegen-backend.md).
- Open when deciding which chapter explains compiletest, ecosystem, performance or codegen backend tests. [Testing the compiler: kinds of tests run by `./x test`](kinds-of-tests.md).
- Open when running the `#[test]` functions of one crate through `./x test`, or deciding where its test module goes. [Package tests: unit, integration and doc tests of `library/` and `compiler/`](package-tests.md).
- Open when source style such as line length or rustfmt layout must pass before review. [Tidy and formatting checks: `./x test tidy` and `./x fmt`](tidy-and-formatting-checks.md).
- Open when code examples in the published books should be tested, or broken links found with `./x test linkchecker`. [Book documentation tests and the documentation link checker](documentation-tests.md).
- Open when verifying that the packaged source distribution unpacks, builds and passes all tests. [`distcheck`: testing the source tarball](distcheck.md).
- Open when running the tests of a program under `src/tools`, or checking toolstate for one that is allowed to fail. [Tool tests: Cargo, Clippy, rustfmt, Miri and bootstrap](tool-tests.md).
- Open when a change may make the compiler slower and its benchmarks should be compared with `main` on the pull request. [Performance testing: rustc-perf and perf runs](performance-testing.md).
- Open when a test needs unstable features on a stable `rustc`, or a nightly compiler must act like a stable one. [`RUSTC_BOOTSTRAP` and stability checks in tests](rustc-bootstrap-and-stability.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
