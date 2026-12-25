# `std::ops::Yeet` struct

```rust
pub struct Yeet<T>(pub T);
```

`std::ops::Yeet`, also `core::ops::Yeet`. Nightly-only: `try_trait_v2_yeet`.

Implement `FromResidual<Yeet<T>>` on your type to enable
`do yeet expr` syntax in functions returning your type.

## Trait implementations

```rust
impl<T: Debug> Debug for Yeet<T>
impl<T> FromResidual<Yeet<()>> for Option<T>
impl<T, E, F: From<E>> FromResidual<Yeet<E>> for Result<T, F>
```

Source: [`try_trait.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/try_trait.rs#L463).
