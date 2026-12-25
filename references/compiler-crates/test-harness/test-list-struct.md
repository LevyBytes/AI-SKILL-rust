# `test::TestList` struct

```rust
pub struct TestList<'a> {
    pub tests: &'a [&'a TestDescAndFn],
    pub order: TestListOrder,
}
```

`test::TestList`. Nightly-only: `test`.

A list of tests, tagged with whether they are sorted by name.

## `new`

```rust
pub fn new(tests: &'a [&'a TestDescAndFn], order: TestListOrder) -> Self
```

`impl<'a> TestList<'a>`. Nightly-only: `test`.

## Trait implementations

```rust
impl<'a> Debug for TestList<'a>
```

Source: [`types.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/test/src/types.rs#L306).
