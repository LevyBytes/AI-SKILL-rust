# Running tests

- Open when every suite should run locally, or the cached results and saved output of earlier tests must be found. [Running tests: the whole collection with `./x test`](whole-test-collection.md).
- Open when a change needs only `tests/ui`, tidy or the standard library tests, at a chosen compiler stage. [Running a subset of the test suites](running-a-subset-of-the-test-suites.md).
- Open when only the UI test being fixed, or the unit tests of one compiler source file, should run. [Running an individual test or unit test module with `--test-args`](running-one-test-with-test-args.md).
- Open when existing tests should run with an extra `-Z` flag, only as `check-pass`, or under Polonius. [Changing how tests compile: `--compiletest-rustc-args`, `--pass` and `--compare-mode`](rustc-args-pass-and-compare-mode.md).
- Open when an intentional change of compiler output makes `.stderr`, `.stdout` or `.fixed` snapshots differ. [Editing and updating the reference files with `--bless`](blessing-reference-files.md).
- Open when test names should be printed instead of dots, or fewer tests should run at once. [Configuring test running: `rust.verbose-tests` and `RUST_TEST_THREADS`](test-output-and-thread-count.md).
- Open when compiling a single test file by hand is quicker than going through compiletest. [Running tests manually with `rustc +stage1`](running-tests-manually.md).
- Open when test programs for another architecture must execute on real hardware over the network. [Running tests on a remote machine with `remote-test-server`](remote-test-server.md).
- Open when tests for an ARM or other unavailable platform should run under emulation as CI does. [Testing on emulators with QEMU](testing-on-emulators.md).
- Open when WebAssembly-only tests need `--target` and a sysroot from the wasi sdk. [Testing on WASI: `wasm32-wasip1` and the wasi sdk](testing-wasm32-wasip1.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
