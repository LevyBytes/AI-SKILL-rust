# `test::test::TestOpts` struct

```rust
pub struct TestOpts {
    pub list: bool,
    pub filters: Vec<String>,
    pub filter_exact: bool,
    pub force_run_in_process: bool,
    pub exclude_should_panic: bool,
    pub run_ignored: RunIgnored,
    pub run_tests: bool,
    pub bench_benchmarks: bool,
    pub logfile: Option<PathBuf>,
    pub nocapture: bool,
    pub color: ColorConfig,
    pub format: OutputFormat,
    pub shuffle: bool,
    pub shuffle_seed: Option<u64>,
    pub test_threads: Option<usize>,
    pub skip: Vec<String>,
    pub time_options: Option<TestTimeOptions>,
    pub fail_fast: bool,
    pub options: Options,
}
```

`test::test::TestOpts`, also `test::TestOpts`. Nightly-only: `test`.

## Fields

- **`fail_fast: bool`**: Stop at first failing test.
  May run a few more tests due to threading, but will
  abort as soon as possible.

## `use_color`

```rust
pub fn use_color(&self) -> bool
```

`impl TestOpts`. Nightly-only: `test`.

## Trait implementations

```rust
impl Debug for TestOpts
```

Source: [`cli.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/test/src/cli.rs#L11).
