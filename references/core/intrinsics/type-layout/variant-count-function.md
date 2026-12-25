# `std::intrinsics::variant_count`: the number of enum variants

```rust
pub const fn variant_count<T>() -> usize
```

`std::intrinsics::variant_count`, also `core::intrinsics::variant_count`. Nightly-only: `core_intrinsics`.

Returns the number of variants of the type `T` cast to a `usize`;
if `T` has no variants, returns `0`. Uninhabited variants will be counted.

[Can only be called at compile time, unlike most intrinsics](needs-drop-function.md).

The to-be-stabilized version of this intrinsic is [`crate::mem::variant_count`](../../mem/variant-count-function.md).

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L2961).
