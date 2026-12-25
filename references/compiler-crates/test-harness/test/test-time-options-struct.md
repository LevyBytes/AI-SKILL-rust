# `test::test::TestTimeOptions` struct

```rust
pub struct TestTimeOptions {
    pub error_on_excess: bool,
    pub unit_threshold: TimeThreshold,
    pub integration_threshold: TimeThreshold,
    pub doctest_threshold: TimeThreshold,
}
```

`test::test::TestTimeOptions`. Nightly-only: `test`.

Structure with parameters for calculating test execution time.

## Fields

- **`error_on_excess: bool`**: Denotes if the test critical execution time limit excess should be considered
  a test failure.

## `new_from_env`

```rust
pub fn new_from_env(error_on_excess: bool) -> Self
```

`impl TestTimeOptions`. Nightly-only: `test`.

## `is_warn`

```rust
pub fn is_warn(&self, test: &TestDesc, exec_time: &TestExecTime) -> bool
```

`impl TestTimeOptions`. Nightly-only: `test`.

## `is_critical`

```rust
pub fn is_critical(&self, test: &TestDesc, exec_time: &TestExecTime) -> bool
```

`impl TestTimeOptions`. Nightly-only: `test`.

## Trait implementations

```rust
impl Copy for TestTimeOptions
impl Clone for TestTimeOptions
impl Debug for TestTimeOptions
impl Default for TestTimeOptions
impl StructuralPartialEq for TestTimeOptions
impl PartialEq for TestTimeOptions
impl Eq for TestTimeOptions
```

Source: [`time.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/test/src/time.rs#L134).
