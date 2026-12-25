# `cargo test`: test options `--no-run` and `--no-fail-fast`

**`--no-run`**

Compile, but don’t run tests.

**`--no-fail-fast`**

Run all tests regardless of failure. Without this flag, Cargo will exit
after the first executable fails. The Rust test harness will run all tests
within the executable to completion, this flag only applies to the executable
as a whole.

Source: [`cargo-test`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-test.html#test-options).
