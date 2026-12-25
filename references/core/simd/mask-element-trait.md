# `core::simd::MaskElement`: integer types a mask can hold

```rust
pub unsafe trait MaskElement: SimdElement<Mask = Self> + SimdCast + PrivateMethods
```

`std::simd::MaskElement`, also `core::simd::MaskElement`. Nightly-only: `portable_simd`.

Marker trait for types that may be used as SIMD mask elements.

## Safety

Type must be a signed integer.

Source: [`masks.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/masks.rs#L64).
