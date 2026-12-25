# `cargo test`: parallel jobs and miscellaneous options with `--jobs` and `--future-incompat-report`

The `--jobs` argument affects the building of the test executable but does not
affect how many threads are used when running the tests. The Rust test harness
includes an option to control the number of threads used:

```
cargo test -j 2 -- --test-threads=2
```

**`--future-incompat-report`**

Displays a future-incompat report for any future-incompatible warnings
produced during execution of this command

See [cargo-report(1)](../../report-commands/cargo-report-description.md)

While `cargo test` involves compilation, it does not provide a `--keep-going`
flag. Use `--no-fail-fast` to run as many tests as possible without stopping at
the first failure. To "compile" as many tests as possible, use `--tests` to
build test binaries separately. For example:

```
cargo build --tests --keep-going
cargo test --tests --no-fail-fast
```

Source: [`cargo-test`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-test.html#miscellaneous-options).
