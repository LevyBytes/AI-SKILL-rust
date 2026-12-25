# `test::TestDesc` struct

```rust
pub struct TestDesc {
    pub name: TestName,
    pub ignore: bool,
    pub ignore_message: Option<&'static str>,
    pub source_file: &'static str,
    pub start_line: usize,
    pub start_col: usize,
    pub end_line: usize,
    pub end_col: usize,
    pub should_panic: ShouldPanic,
    pub compile_fail: bool,
    pub no_run: bool,
    pub test_type: TestType,
}
```

`test::TestDesc`. Nightly-only: `test`.

## `padded_name`

```rust
pub fn padded_name(&self, column_count: usize, align: NamePadding) -> String
```

`impl TestDesc`. Nightly-only: `test`.

## `test_mode`

```rust
pub fn test_mode(&self) -> Option<&'static str>
```

`impl TestDesc`. Nightly-only: `test`.

Returns None for ignored test or tests that are just run, otherwise returns a description of the type of test.
Descriptions include "should panic", "compile fail" and "compile".

## Trait implementations

```rust
impl Clone for TestDesc
impl Debug for TestDesc
```

Source: [`types.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/test/src/types.rs#L199).
