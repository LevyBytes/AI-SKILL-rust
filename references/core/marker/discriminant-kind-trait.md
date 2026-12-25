# `std::marker::DiscriminantKind` trait

```rust
pub trait DiscriminantKind
```

`std::marker::DiscriminantKind`, also `core::marker::DiscriminantKind`. Nightly-only: `discriminant_kind`.

Compiler-internal trait used to indicate the type of enum discriminants.

This trait is automatically implemented for every type and does not add any
guarantees to [`mem::Discriminant`](../mem/discriminant-struct.md). It is **undefined behavior** to transmute
between `DiscriminantKind::Discriminant` and `mem::Discriminant`.

## `Discriminant`

```rust
type Discriminant: Clone + Copy + Debug + Eq + PartialEq + Hash + Send + Sync + Unpin
```

Required. Nightly-only: `discriminant_kind`.

The type of the discriminant, which must satisfy the trait
bounds required by `mem::Discriminant`.

Source: [`marker.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/marker.rs#L883).
