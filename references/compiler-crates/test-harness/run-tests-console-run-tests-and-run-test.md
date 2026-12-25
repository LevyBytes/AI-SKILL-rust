# `test::run_tests_console`, `run_tests` and `run_test`

## `run_tests_console`

```rust
pub fn run_tests_console(opts: &TestOpts, tests: TestList<'_>) -> Result<bool>
```

`test::run_tests_console`. Nightly-only: `test`.

A simple console test runner.
Runs provided tests reporting process and results to the stdout.

## `run_tests`

```rust
pub fn run_tests<F>(
    opts: &TestOpts,
    filtered_tests: Vec<TestDescAndFn>,
    all_tests_len: usize,
    notify_about_test_event: F,
) -> Result<()>
where
    F: FnMut(TestEvent) -> Result<()>,
```

`test::run_tests`. Nightly-only: `test`.

## `run_test`

```rust
pub fn run_test(
    opts: &TestOpts,
    force_ignore: bool,
    id: TestId,
    test: TestDescAndFn,
    strategy: RunStrategy,
    monitor_ch: Sender<CompletedTest>,
) -> Option<JoinHandle<()>>
```

`test::run_test`. Nightly-only: `test`.

Source: [`console.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/test/src/console.rs#L310), [`test`](https://github.com/rust-lang/rust/blob/1.100.1/library/test/src/lib.rs).
