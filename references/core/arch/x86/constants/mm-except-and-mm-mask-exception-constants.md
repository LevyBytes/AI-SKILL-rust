# MXCSR constants for exceptions: `_MM_EXCEPT_*` flags and `_MM_MASK_*` masks

Constants of `std::arch::x86` and `x86_64`. Stable since 1.89.0 unless an entry says otherwise.

## `_MM_EXCEPT_*` constants

```rust
/// See [`_mm_setcsr`](fn._mm_setcsr.html)
// Stable since 1.27.0
pub const _MM_EXCEPT_INVALID: u32 = 0x0001;

/// See [`_mm_setcsr`](fn._mm_setcsr.html)
// Stable since 1.27.0
pub const _MM_EXCEPT_DENORM: u32 = 0x0002;

/// See [`_mm_setcsr`](fn._mm_setcsr.html)
// Stable since 1.27.0
pub const _MM_EXCEPT_DIV_ZERO: u32 = 0x0004;

/// See [`_mm_setcsr`](fn._mm_setcsr.html)
// Stable since 1.27.0
pub const _MM_EXCEPT_OVERFLOW: u32 = 0x0008;

/// See [`_mm_setcsr`](fn._mm_setcsr.html)
// Stable since 1.27.0
pub const _MM_EXCEPT_UNDERFLOW: u32 = 0x0010;

/// See [`_mm_setcsr`](fn._mm_setcsr.html)
// Stable since 1.27.0
pub const _MM_EXCEPT_INEXACT: u32 = 0x0020;

/// See [`_MM_GET_EXCEPTION_STATE`](fn._MM_GET_EXCEPTION_STATE.html)
// Stable since 1.27.0
pub const _MM_EXCEPT_MASK: u32 = 0x003f;
```

## `_MM_MASK_*` constants

```rust
/// See [`_mm_setcsr`](fn._mm_setcsr.html)
// Stable since 1.27.0
pub const _MM_MASK_INVALID: u32 = 0x0080;

/// See [`_mm_setcsr`](fn._mm_setcsr.html)
// Stable since 1.27.0
pub const _MM_MASK_DENORM: u32 = 0x0100;

/// See [`_mm_setcsr`](fn._mm_setcsr.html)
// Stable since 1.27.0
pub const _MM_MASK_DIV_ZERO: u32 = 0x0200;

/// See [`_mm_setcsr`](fn._mm_setcsr.html)
// Stable since 1.27.0
pub const _MM_MASK_OVERFLOW: u32 = 0x0400;

/// See [`_mm_setcsr`](fn._mm_setcsr.html)
// Stable since 1.27.0
pub const _MM_MASK_UNDERFLOW: u32 = 0x0800;

/// See [`_mm_setcsr`](fn._mm_setcsr.html)
// Stable since 1.27.0
pub const _MM_MASK_INEXACT: u32 = 0x1000;

/// See [`_MM_GET_EXCEPTION_MASK`](fn._MM_GET_EXCEPTION_MASK.html)
// Stable since 1.27.0
pub const _MM_MASK_MASK: u32 = 0x1f80;
```

Source: [`sse.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse.rs#L1668).
