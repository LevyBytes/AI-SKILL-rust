# MXCSR constants for modes: `_MM_ROUND_*` and `_MM_FLUSH_ZERO_*`

Constants of `std::arch::x86` and `x86_64`. Stable since 1.89.0 unless an entry says otherwise.

## `_MM_ROUND_*` constants

```rust
/// See [`_mm_setcsr`](fn._mm_setcsr.html)
// Stable since 1.27.0
pub const _MM_ROUND_NEAREST: u32 = 0x0000;

/// See [`_mm_setcsr`](fn._mm_setcsr.html)
// Stable since 1.27.0
pub const _MM_ROUND_DOWN: u32 = 0x2000;

/// See [`_mm_setcsr`](fn._mm_setcsr.html)
// Stable since 1.27.0
pub const _MM_ROUND_UP: u32 = 0x4000;

/// See [`_mm_setcsr`](fn._mm_setcsr.html)
// Stable since 1.27.0
pub const _MM_ROUND_TOWARD_ZERO: u32 = 0x6000;

/// See [`_MM_GET_ROUNDING_MODE`](fn._MM_GET_ROUNDING_MODE.html)
// Stable since 1.27.0
pub const _MM_ROUND_MASK: u32 = 0x6000;
```

## `_MM_FLUSH_*` constants

```rust
/// See [`_MM_GET_FLUSH_ZERO_MODE`](fn._MM_GET_FLUSH_ZERO_MODE.html)
// Stable since 1.27.0
pub const _MM_FLUSH_ZERO_MASK: u32 = 0x8000;

/// See [`_mm_setcsr`](fn._mm_setcsr.html)
// Stable since 1.27.0
pub const _MM_FLUSH_ZERO_ON: u32 = 0x8000;

/// See [`_mm_setcsr`](fn._mm_setcsr.html)
// Stable since 1.27.0
pub const _MM_FLUSH_ZERO_OFF: u32 = 0x0000;
```

Source: [`sse.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse.rs#L1712).
