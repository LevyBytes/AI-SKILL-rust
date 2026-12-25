# `std::intrinsics::fabs`: absolute value

```rust
pub const fn fabs<T: FloatPrimitive>(x: T) -> T
```

`std::intrinsics::fabs`, also `core::intrinsics::fabs`. Nightly-only: `core_intrinsics`; const is nightly-only: `core_intrinsics`.

Returns the absolute value of a floating-point value.

The stabilized versions of this intrinsic are available on the float
primitives via the `abs` method. For example, [`f32::abs`](../../primitive-types/float-types/abs.md).

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L3685).
