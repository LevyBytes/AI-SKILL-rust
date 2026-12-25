# Arm tuple types `float16x4x2_t` to `float16x4x4_t` and `float16x8x2_t` to `float16x8x4_t`

Vector and register types of `std::arch::arm`. Stable since 1.59.0 unless an entry says otherwise.

## `float16x4x2_t`, `float16x4x3_t`, `float16x4x4_t` and 3 more

```rust
/// Arm-specific type containing two `float16x4_t` vectors.
// Stable since 1.94.0
#[repr(C)]
pub struct float16x4x2_t(pub float16x4_t, pub float16x4_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing three `float16x4_t` vectors.
// Stable since 1.94.0
#[repr(C)]
pub struct float16x4x3_t(pub float16x4_t, pub float16x4_t, pub float16x4_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing four `float16x4_t` vectors.
// Stable since 1.94.0
#[repr(C)]
pub struct float16x4x4_t(pub float16x4_t, pub float16x4_t, pub float16x4_t, pub float16x4_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing two `float16x8_t` vectors.
// Stable since 1.94.0
#[repr(C)]
pub struct float16x8x2_t(pub float16x8_t, pub float16x8_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing three `float16x8_t` vectors.
// Stable since 1.94.0
#[repr(C)]
pub struct float16x8x3_t(pub float16x8_t, pub float16x8_t, pub float16x8_t);
// Implements Copy, Clone, Debug

/// Arm-specific type containing four `float16x8_t` vectors.
// Stable since 1.94.0
#[repr(C)]
pub struct float16x8x4_t(pub float16x8_t, pub float16x8_t, pub float16x8_t, pub float16x8_t);
// Implements Copy, Clone, Debug
```

Source: [`neon`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/neon/mod.rs#L759).
