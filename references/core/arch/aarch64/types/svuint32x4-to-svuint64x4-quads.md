# AArch64 types `svuint32x4_t`, `svfloat64x4_t`, `svint64x4_t` and `svuint64x4_t`

Vector and register types of `std::arch::aarch64`. Nightly-only: `stdarch_aarch64_sve` unless an entry says otherwise.

## `svuint32x4_t`, `svfloat64x4_t`, `svint64x4_t` and `svuint64x4_t`

```rust
/// Four-element tuple of scalable vectors of type svuint32_t
pub struct svuint32x4_t(/* private fields */);
// Implements Clone, Copy

/// Four-element tuple of scalable vectors of type svfloat64_t
pub struct svfloat64x4_t(/* private fields */);
// Implements Clone, Copy

/// Four-element tuple of scalable vectors of type svint64_t
pub struct svint64x4_t(/* private fields */);
// Implements Clone, Copy

/// Four-element tuple of scalable vectors of type svuint64_t
pub struct svuint64x4_t(/* private fields */);
// Implements Clone, Copy
```

Source: [`sve`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/aarch64/sve/mod.rs#L206).
