# `std::thread::AccessError` struct

```rust
#[non_exhaustive]
pub struct AccessError;
```

`std::thread::AccessError`. Stable since 1.26.0.

An error returned by [`LocalKey::try_with`](local-key-struct/with-and-try-with.md#try_with).

## Trait implementations

```rust
impl Clone for AccessError
impl Copy for AccessError
impl Eq for AccessError
impl StructuralPartialEq for AccessError
impl PartialEq for AccessError
impl Debug for AccessError
impl Display for AccessError
impl Error for AccessError
```

Source: [`local.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/local.rs#L361).
