# Arm tuple types `uint64x2x3_t`, `uint64x2x4_t`, `poly64x1x2_t` to `poly64x1x4_t` and `poly64x2x2_t` to `poly64x2x4_t`

Vector and register types of `std::arch::arm`. Stable since 1.59.0 unless an entry says otherwise.

## `uint64x2x3_t`, `uint64x2x4_t`, `poly64x1x2_t` and 5 more

```rust
/// Arm-specific type containing three `uint64x2_t` vectors.
#[repr(C)]
pub struct uint64x2x3_t(pub uint64x2_t, pub uint64x2_t, pub uint64x2_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing four `uint64x2_t` vectors.
#[repr(C)]
pub struct uint64x2x4_t(pub uint64x2_t, pub uint64x2_t, pub uint64x2_t, pub uint64x2_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing two `poly64x1_t` vectors.
#[repr(C)]
pub struct poly64x1x2_t(pub poly64x1_t, pub poly64x1_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing three `poly64x1_t` vectors.
#[repr(C)]
pub struct poly64x1x3_t(pub poly64x1_t, pub poly64x1_t, pub poly64x1_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing four `poly64x1_t` vectors.
#[repr(C)]
pub struct poly64x1x4_t(pub poly64x1_t, pub poly64x1_t, pub poly64x1_t, pub poly64x1_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing two `poly64x2_t` vectors.
#[repr(C)]
pub struct poly64x2x2_t(pub poly64x2_t, pub poly64x2_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing three `poly64x2_t` vectors.
#[repr(C)]
pub struct poly64x2x3_t(pub poly64x2_t, pub poly64x2_t, pub poly64x2_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing four `poly64x2_t` vectors.
#[repr(C)]
pub struct poly64x2x4_t(pub poly64x2_t, pub poly64x2_t, pub poly64x2_t, pub poly64x2_t);
// Implements Copy, Clone, Debug
```

Source: [`neon`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/mod.rs#L1059).
