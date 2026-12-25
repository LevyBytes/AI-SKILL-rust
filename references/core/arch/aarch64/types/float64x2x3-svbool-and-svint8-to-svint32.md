# AArch64 types `float64x2x3_t`, `float64x2x4_t`, `svbool_t`, `svint8_t`, `svuint8_t`, `svint16_t`, `svuint16_t`, `svfloat32_t` and `svint32_t`

Vector and register types of `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve` unless an entry says otherwise.

## `float64x2x3_t`, `float64x2x4_t`, `svbool_t` and 6 more

```rust
/// ARM-specific type containing three `float64x2_t` vectors.
// Stable since 1.59.0
#[repr(C)]
pub struct float64x2x3_t(pub float64x2_t, pub float64x2_t, pub float64x2_t);
// Implements Copy, Clone, Debug

/// ARM-specific type containing four `float64x2_t` vectors.
// Stable since 1.59.0
#[repr(C)]
pub struct float64x2x4_t(pub float64x2_t, pub float64x2_t, pub float64x2_t, pub float64x2_t);
// Implements Copy, Clone, Debug

/// Scalable vector of type bool
pub struct svbool_t(/* private fields */);
// Implements Clone, Copy

/// Scalable vector of type i8
pub struct svint8_t(/* private fields */);
// Implements Clone, Copy

/// Scalable vector of type u8
pub struct svuint8_t(/* private fields */);
// Implements Clone, Copy

/// Scalable vector of type i16
pub struct svint16_t(/* private fields */);
// Implements Clone, Copy

/// Scalable vector of type u16
pub struct svuint16_t(/* private fields */);
// Implements Clone, Copy

/// Scalable vector of type f32
pub struct svfloat32_t(/* private fields */);
// Implements Clone, Copy

/// Scalable vector of type i32
pub struct svint32_t(/* private fields */);
// Implements Clone, Copy
```

Source: [`neon`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/neon/mod.rs#L60).
