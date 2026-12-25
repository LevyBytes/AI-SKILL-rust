# `std::intrinsics::three_way_compare`: `Ordering` of two integers or characters

```rust
pub const fn three_way_compare<T: Copy>(lhs: T, rhss: T) -> Ordering
```

`std::intrinsics::three_way_compare`, also `core::intrinsics::three_way_compare`. Nightly-only: `core_intrinsics`.

Does a three-way comparison between the two arguments,
which must be of character or integer (signed or unsigned) type.

This was originally added because it greatly simplified the MIR in `cmp`
implementations, and then LLVM 20 added a backend intrinsic for it too.

The stabilized version of this intrinsic is [`Ord::cmp`](../../cmp/ord-trait/cmp.md).

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L1947).
