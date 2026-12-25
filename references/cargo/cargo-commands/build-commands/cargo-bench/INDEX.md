# `cargo bench` command

- Open when giving `cargo bench` an option that means the same for other commands, such as `--manifest-path`, `--ignore-rust-version`, `--locked` and `--offline`. [Options shared by Cargo commands](../../shared-options/INDEX.md).
- Open when running `#[bench]` functions, passing arguments such as `--exact` to libtest after `--`, or finding a benchmark's profile and working directory. [`cargo bench` command: synopsis, description and examples](cargo-bench-description.md).
- Open when benchmarks should only compile, or all of them should run although one executable fails. [`cargo bench`: benchmark options `--no-run` and `--no-fail-fast`](cargo-bench-no-run-and-no-fail-fast.md).
- Open when `cargo bench` should cover one workspace member, or when asking which targets it builds and runs without flags, how a manifest entry turns one off, or when `CARGO_BIN_EXE_<name>` is set. [`cargo bench`: packages with `-p` and `--workspace`, and target selection by default, through the `bench` setting and with `--lib`](cargo-bench-target-selection-defaults.md).
- Open when `cargo bench` should cover one named program or integration test, or every target of one kind. [`cargo bench`: target selection flags `--bin`, `--example`, `--test`, `--bench` and `--all-targets`](cargo-bench-target-selection-flags.md).
- Open when cross-compiling to another architecture or choosing optimized or custom settings with `cargo bench`. [`cargo bench`: compilation options `--target` and `--profile`](cargo-bench-compilation-options.md).
- Open when text that passing benchmarks print does not appear on the terminal. [`cargo bench`: showing the output of passing benchmarks with `--no-capture`](cargo-bench-no-capture.md).
- Open when limiting how many crates `cargo bench` compiles at once, or looking for `--keep-going`, which it lacks; the benchmarks themselves run in a single thread. [`cargo bench`: parallel jobs and miscellaneous options with `--jobs`](cargo-bench-parallel-job-options.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
