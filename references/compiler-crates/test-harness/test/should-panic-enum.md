# `test::test::ShouldPanic` enum

```rust
pub enum ShouldPanic {
    No,
    Yes,
    YesWithMessage(&'static str),
}
```

`test::test::ShouldPanic`, also `test::ShouldPanic`. Nightly-only: `test`.

Whether test is expected to panic or not

## Trait implementations

```rust
impl Copy for ShouldPanic
impl Clone for ShouldPanic
impl Debug for ShouldPanic
impl StructuralPartialEq for ShouldPanic
impl PartialEq for ShouldPanic
impl Eq for ShouldPanic
impl Hash for ShouldPanic
```

Source: [`options.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/test/src/options.rs#L12).
