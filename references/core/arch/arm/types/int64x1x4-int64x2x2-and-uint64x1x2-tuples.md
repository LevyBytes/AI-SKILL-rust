# Arm tuple types `int64x1x4_t`, `int64x2x2_t` to `int64x2x4_t`, `uint64x1x2_t` to `uint64x1x4_t` and `uint64x2x2_t`

Vector and register types of `std::arch::arm`. Stable since 1.59.0 unless an entry says otherwise.

## `int64x1x4_t`, `int64x2x2_t`, `int64x2x3_t` and 5 more

```rust
/// Arm-specific type containing four `int64x1_t` vectors.
#[repr(C)]
pub struct int64x1x4_t(pub int64x1_t, pub int64x1_t, pub int64x1_t, pub int64x1_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing two `int64x2_t` vectors.
#[repr(C)]
pub struct int64x2x2_t(pub int64x2_t, pub int64x2_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing three `int64x2_t` vectors.
#[repr(C)]
pub struct int64x2x3_t(pub int64x2_t, pub int64x2_t, pub int64x2_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing four `int64x2_t` vectors.
#[repr(C)]
pub struct int64x2x4_t(pub int64x2_t, pub int64x2_t, pub int64x2_t, pub int64x2_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing two `uint64x1_t` vectors.
#[repr(C)]
pub struct uint64x1x2_t(pub uint64x1_t, pub uint64x1_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing three `uint64x1_t` vectors.
#[repr(C)]
pub struct uint64x1x3_t(pub uint64x1_t, pub uint64x1_t, pub uint64x1_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing four `uint64x1_t` vectors.
#[repr(C)]
pub struct uint64x1x4_t(pub uint64x1_t, pub uint64x1_t, pub uint64x1_t, pub uint64x1_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing two `uint64x2_t` vectors.
#[repr(C)]
pub struct uint64x2x2_t(pub uint64x2_t, pub uint64x2_t);
// Implements Copy, Clone, Debug
```

Source: [`neon`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/mod.rs#L955).
