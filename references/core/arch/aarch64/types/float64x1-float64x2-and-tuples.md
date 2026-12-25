# AArch64 types `float64x1_t`, `float64x2_t`, `float64x1x2_t` to `float64x1x4_t` and `float64x2x2_t`

Vector and register types of `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve` unless an entry says otherwise.

## `float64x1_t`, `float64x2_t`, `float64x1x2_t` and 3 more

```rust
/// ARM-specific 64-bit wide vector of one packed `f64`.
// Stable since 1.59.0
#[repr(simd)]
pub struct float64x1_t(/* private fields */);
// Implements Copy, Clone, Debug

/// ARM-specific 128-bit wide vector of two packed `f64`.
// Stable since 1.59.0
#[repr(simd)]
pub struct float64x2_t(/* private fields */);
// Implements Copy, Clone, Debug

/// ARM-specific type containing two `float64x1_t` vectors.
// Stable since 1.59.0
#[repr(C)]
pub struct float64x1x2_t(pub float64x1_t, pub float64x1_t);
// Implements Copy, Clone, Debug

/// ARM-specific type containing three `float64x1_t` vectors.
// Stable since 1.59.0
#[repr(C)]
pub struct float64x1x3_t(pub float64x1_t, pub float64x1_t, pub float64x1_t);
// Implements Copy, Clone, Debug

/// ARM-specific type containing four `float64x1_t` vectors.
// Stable since 1.59.0
#[repr(C)]
pub struct float64x1x4_t(pub float64x1_t, pub float64x1_t, pub float64x1_t, pub float64x1_t);
// Implements Copy, Clone, Debug

/// ARM-specific type containing two `float64x2_t` vectors.
// Stable since 1.59.0
#[repr(C)]
pub struct float64x2x2_t(pub float64x2_t, pub float64x2_t);
// Implements Copy, Clone, Debug
```

Source: [`neon`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/mod.rs#L21).
