# `test::test::TestExecTime` struct

```rust
pub struct TestExecTime(pub Duration);
```

`test::test::TestExecTime`. Nightly-only: `test`.

The measured execution time of a unit test.

## Trait implementations

```rust
impl Debug for TestExecTime
impl Clone for TestExecTime
impl StructuralPartialEq for TestExecTime
impl PartialEq for TestExecTime
impl Display for TestExecTime
```

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/test/src/time.rs#L66).
