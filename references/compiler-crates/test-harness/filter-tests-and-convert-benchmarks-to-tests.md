# `test::filter_tests` and `convert_benchmarks_to_tests`

## `filter_tests`

```rust
pub fn filter_tests(opts: &TestOpts, tests: TestList<'_>) -> Vec<TestDescAndFn>
```

`test::filter_tests`. Nightly-only: `test`.

## `convert_benchmarks_to_tests`

```rust
pub fn convert_benchmarks_to_tests(tests: Vec<TestDescAndFn>) -> Vec<TestDescAndFn>
```

`test::convert_benchmarks_to_tests`. Nightly-only: `test`.

Source: [`test`](https://github.com/rust-lang/rust/blob/1.100.1/library/test/src/lib.rs#L507).
