# `std::intrinsics::float_to_int_unchecked`: converting without a range check

```rust
pub unsafe fn float_to_int_unchecked<Float: FloatPrimitive, Int: Copy>(
    value: Float,
) -> Int
```

`std::intrinsics::float_to_int_unchecked`, also `core::intrinsics::float_to_int_unchecked`. Nightly-only: `core_intrinsics`.

Converts with LLVM’s fptoui/fptosi, which may return undef for values out of range
(<https://github.com/rust-lang/rust/issues/10184>)

Stabilized as [`f32::to_int_unchecked`](../../primitive-types/float-types/conversion/to-int-unchecked.md) and [`f64::to_int_unchecked`](../../primitive-types/float-types/conversion/to-int-unchecked.md).

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L1695).
