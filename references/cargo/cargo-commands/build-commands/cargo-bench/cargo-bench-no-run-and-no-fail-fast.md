# `cargo bench`: benchmark options `--no-run` and `--no-fail-fast`

**`--no-run`**

Compile, but don’t run benchmarks.

**`--no-fail-fast`**

Run all benchmarks regardless of failure. Without this flag, Cargo will exit
after the first executable fails. The Rust test harness will run all benchmarks
within the executable to completion, this flag only applies to the executable
as a whole.

Source: [`cargo-bench`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-bench.html#benchmark-options).
