# `test::TestName` enum

```rust
pub enum TestName {
    StaticTestName(&'static str),
    DynTestName(String),
    AlignedTestName(Cow<'static, str>, NamePadding),
}
```

`test::TestName`. Nightly-only: `test`.

## `as_slice`

```rust
pub fn as_slice(&self) -> &str
```

`impl TestName`. Nightly-only: `test`.

## `padding`

```rust
pub fn padding(&self) -> NamePadding
```

`impl TestName`. Nightly-only: `test`.

## `with_padding`

```rust
pub fn with_padding(&self, padding: NamePadding) -> TestName
```

`impl TestName`. Nightly-only: `test`.

## Trait implementations

```rust
impl Clone for TestName
impl StructuralPartialEq for TestName
impl PartialEq for TestName
impl Eq for TestName
impl Hash for TestName
impl Debug for TestName
impl Display for TestName
```

Source: [`types.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/test/src/types.rs#L42).
