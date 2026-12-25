# `test::test::TestResult` enum

```rust
pub enum TestResult {
    TrOk,
    TrFailed,
    TrFailedMsg(String),
    TrIgnored,
    TrBench(BenchSamples),
    TrTimedFail,
}
```

`test::test::TestResult`. Nightly-only: `test`.

## Trait implementations

```rust
impl Debug for TestResult
impl Clone for TestResult
impl StructuralPartialEq for TestResult
impl PartialEq for TestResult
```

Source: [`test_result.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/test/src/test_result.rs#L31).
