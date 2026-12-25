# `test::TestDescAndFn` struct

```rust
pub struct TestDescAndFn {
    pub desc: TestDesc,
    pub testfn: TestFn,
}
```

`test::TestDescAndFn`. Nightly-only: `test`.

## `new_doctest`

```rust
pub const fn new_doctest(
    test_name: &'static str,
    ignore: bool,
    source_file: &'static str,
    start_line: usize,
    no_run: bool,
    should_panic: bool,
    testfn: TestFn,
) -> Self
```

`impl TestDescAndFn`. Nightly-only: `test`.

## Trait implementations

```rust
impl Clone for TestDescAndFn
impl Debug for TestDescAndFn
```

Source: [`types.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/test/src/types.rs#L251).
