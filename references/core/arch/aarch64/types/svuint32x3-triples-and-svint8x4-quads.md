# AArch64 types `svuint32x3_t`, `svfloat64x3_t`, `svint64x3_t`, `svuint64x3_t` and the quads `svint8x4_t` to `svint32x4_t`

Vector and register types of `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve` unless an entry says otherwise.

## `svuint32x3_t`, `svfloat64x3_t`, `svint64x3_t` and 7 more

```rust
/// Three-element tuple of scalable vectors of type svuint32_t
pub struct svuint32x3_t(/* private fields */);
// Implements Clone, Copy

/// Three-element tuple of scalable vectors of type svfloat64_t
pub struct svfloat64x3_t(/* private fields */);
// Implements Clone, Copy

/// Three-element tuple of scalable vectors of type svint64_t
pub struct svint64x3_t(/* private fields */);
// Implements Clone, Copy

/// Three-element tuple of scalable vectors of type svuint64_t
pub struct svuint64x3_t(/* private fields */);
// Implements Clone, Copy

/// Four-element tuple of scalable vectors of type svint8_t
pub struct svint8x4_t(/* private fields */);
// Implements Clone, Copy

/// Four-element tuple of scalable vectors of type svuint8_t
pub struct svuint8x4_t(/* private fields */);
// Implements Clone, Copy

/// Four-element tuple of scalable vectors of type svint16_t
pub struct svint16x4_t(/* private fields */);
// Implements Clone, Copy

/// Four-element tuple of scalable vectors of type svuint16_t
pub struct svuint16x4_t(/* private fields */);
// Implements Clone, Copy

/// Four-element tuple of scalable vectors of type svfloat32_t
pub struct svfloat32x4_t(/* private fields */);
// Implements Clone, Copy

/// Four-element tuple of scalable vectors of type svint32_t
pub struct svint32x4_t(/* private fields */);
// Implements Clone, Copy
```

Source: [`sve`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/mod.rs#L206).
