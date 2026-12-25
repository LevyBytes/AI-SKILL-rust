# AArch64 types `svuint32_t`, `svfloat64_t`, `svint64_t`, `svuint64_t` and the pairs `svint8x2_t` to `svint32x2_t`

Vector and register types of `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve` unless an entry says otherwise.

## `svuint32_t`, `svfloat64_t`, `svint64_t` and 7 more

```rust
/// Scalable vector of type u32
pub struct svuint32_t(/* private fields */);
// Implements Clone, Copy

/// Scalable vector of type f64
pub struct svfloat64_t(/* private fields */);
// Implements Clone, Copy

/// Scalable vector of type i64
pub struct svint64_t(/* private fields */);
// Implements Clone, Copy

/// Scalable vector of type u64
pub struct svuint64_t(/* private fields */);
// Implements Clone, Copy

/// Two-element tuple of scalable vectors of type svint8_t
pub struct svint8x2_t(/* private fields */);
// Implements Clone, Copy

/// Two-element tuple of scalable vectors of type svuint8_t
pub struct svuint8x2_t(/* private fields */);
// Implements Clone, Copy

/// Two-element tuple of scalable vectors of type svint16_t
pub struct svint16x2_t(/* private fields */);
// Implements Clone, Copy

/// Two-element tuple of scalable vectors of type svuint16_t
pub struct svuint16x2_t(/* private fields */);
// Implements Clone, Copy

/// Two-element tuple of scalable vectors of type svfloat32_t
pub struct svfloat32x2_t(/* private fields */);
// Implements Clone, Copy

/// Two-element tuple of scalable vectors of type svint32_t
pub struct svint32x2_t(/* private fields */);
// Implements Clone, Copy
```

Source: [`sve`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/mod.rs#L171).
