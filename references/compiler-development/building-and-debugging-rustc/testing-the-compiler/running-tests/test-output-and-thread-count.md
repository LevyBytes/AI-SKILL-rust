# Configuring test running: `rust.verbose-tests` and `RUST_TEST_THREADS`

There are a few options for running tests:

* `bootstrap.toml` has the `rust.verbose-tests` option.
  If `false`, each test will print a single dot (the default).
  If `true`, the name of every test will be printed.
  This is equivalent to the `--quiet` option in the [Rust test
  harness](../../../../compiler/tests/test-harness-and-attributes.md).
* The environment variable `RUST_TEST_THREADS` can be set to the number of
  concurrent threads to use for testing.

Source: [`running`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/running.md#configuring-test-running).
