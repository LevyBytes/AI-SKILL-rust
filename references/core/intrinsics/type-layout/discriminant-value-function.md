# `std::intrinsics::discriminant_value`: the tag of an enum value

```rust
pub const fn discriminant_value<T>(v: &T) -> <T as DiscriminantKind>::Discriminant
```

`std::intrinsics::discriminant_value`, also `core::intrinsics::discriminant_value`. Nightly-only: `core_intrinsics`.

Returns the value of the discriminant for the variant in 'v';
if `T` has no discriminant, returns `0`.

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

The stabilized version of this intrinsic is [`core::mem::discriminant`](../../mem/discriminant-function.md).

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L2344).
