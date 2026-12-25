# `cargo test` command

- Open when giving `cargo test` an option that means the same for other commands, such as `--manifest-path`, `--ignore-rust-version`, `--locked` and `--offline`. [Options shared by Cargo commands](../../shared-options/INDEX.md).
- Open when filtering tests by name, passing arguments to libtest after `--`, or asking how documentation tests run and which directory each test starts in. [`cargo test` command: synopsis and description](cargo-test-description.md).
- Open when tests should only compile, or all test executables should run although one fails. [`cargo test`: test options `--no-run` and `--no-fail-fast`](cargo-test-no-run-and-no-fail-fast.md).
- Open when `cargo test` should cover one workspace member, or when asking which targets it builds and runs without flags, how a manifest entry turns one off, or when `CARGO_BIN_EXE_<name>` is set. [`cargo test`: packages with `-p` and `--workspace`, and target selection by default, through the `test` setting and with `--lib`](cargo-test-target-selection-defaults.md).
- Open when `cargo test` should cover one named program or integration test, or every target of one kind, or only the library's documentation tests. [`cargo test`: target selection flags `--bin`, `--example`, `--test`, `--bench`, `--all-targets` and `--doc`](cargo-test-target-selection-flags.md).
- Open when cross-compiling to another architecture or choosing optimized or custom settings with `cargo test`. [`cargo test`: compilation options `--target`, `--release` and `--profile`](cargo-test-compilation-options.md).
- Open when text that passing tests print does not appear on the terminal. [`cargo test`: showing the output of passing tests with `--no-capture`](cargo-test-no-capture.md).
- Open when setting the number of compile jobs apart from the number of test threads, building every test although one fails, or asking for a report on code that later compilers reject. [`cargo test`: parallel jobs and miscellaneous options with `--jobs` and `--future-incompat-report`](cargo-test-parallel-job-options.md).
- Open when copying a command line that runs all tests, or one test in one integration test file, or handling the return code in CI. [`cargo test`: examples and exit status](cargo-test-examples.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
