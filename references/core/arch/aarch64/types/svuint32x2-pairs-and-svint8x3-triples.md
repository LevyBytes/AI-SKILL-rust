# AArch64 types `svuint32x2_t`, `svfloat64x2_t`, `svint64x2_t`, `svuint64x2_t` and the triples `svint8x3_t` to `svint32x3_t`

Vector and register types of `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve` unless an entry says otherwise.

## `svuint32x2_t`, `svfloat64x2_t`, `svint64x2_t` and 7 more

```rust
/// Two-element tuple of scalable vectors of type svuint32_t
pub struct svuint32x2_t(/* private fields */);
// Implements Clone, Copy

/// Two-element tuple of scalable vectors of type svfloat64_t
pub struct svfloat64x2_t(/* private fields */);
// Implements Clone, Copy

/// Two-element tuple of scalable vectors of type svint64_t
pub struct svint64x2_t(/* private fields */);
// Implements Clone, Copy

/// Two-element tuple of scalable vectors of type svuint64_t
pub struct svuint64x2_t(/* private fields */);
// Implements Clone, Copy

/// Three-element tuple of scalable vectors of type svint8_t
pub struct svint8x3_t(/* private fields */);
// Implements Clone, Copy

/// Three-element tuple of scalable vectors of type svuint8_t
pub struct svuint8x3_t(/* private fields */);
// Implements Clone, Copy

/// Three-element tuple of scalable vectors of type svint16_t
pub struct svint16x3_t(/* private fields */);
// Implements Clone, Copy

/// Three-element tuple of scalable vectors of type svuint16_t
pub struct svuint16x3_t(/* private fields */);
// Implements Clone, Copy

/// Three-element tuple of scalable vectors of type svfloat32_t
pub struct svfloat32x3_t(/* private fields */);
// Implements Clone, Copy

/// Three-element tuple of scalable vectors of type svint32_t
pub struct svint32x3_t(/* private fields */);
// Implements Clone, Copy
```

Source: [`sve`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/mod.rs#L206).
