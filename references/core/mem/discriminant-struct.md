# `std::mem::Discriminant` struct

```rust
pub struct Discriminant<T>(/* private fields */);
```

`std::mem::Discriminant`, also `core::mem::Discriminant`. Stable since 1.21.0.

Opaque type representing the discriminant of an enum.

See the [`discriminant`](discriminant-function.md) function in this module for more information.

## Trait implementations

```rust
impl<T> Copy for Discriminant<T>
impl<T> Clone for Discriminant<T>
impl<T> PartialEq for Discriminant<T>
impl<T> Eq for Discriminant<T>
impl<T> Hash for Discriminant<T>
impl<T> Debug for Discriminant<T>
```

Source: [`mem`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/mod.rs#L1286).
