# `_MM_FROUND_*` rounding controls

Constants of `std::arch::x86` and `x86_64`. Stable since 1.89.0 unless an entry says otherwise.

## `_MM_FROUND_*` constants

```rust
/// round to nearest
// Stable since 1.27.0
pub const _MM_FROUND_TO_NEAREST_INT: i32 = 0x00;

/// round down
// Stable since 1.27.0
pub const _MM_FROUND_TO_NEG_INF: i32 = 0x01;

/// round up
// Stable since 1.27.0
pub const _MM_FROUND_TO_POS_INF: i32 = 0x02;

/// truncate
// Stable since 1.27.0
pub const _MM_FROUND_TO_ZERO: i32 = 0x03;

/// use MXCSR.RC; see `vendor::_MM_SET_ROUNDING_MODE`
// Stable since 1.27.0
pub const _MM_FROUND_CUR_DIRECTION: i32 = 0x04;

/// do not suppress exceptions
// Stable since 1.27.0
pub const _MM_FROUND_RAISE_EXC: i32 = 0x00;

/// suppress exceptions
// Stable since 1.27.0
pub const _MM_FROUND_NO_EXC: i32 = 0x08;

/// round to nearest and do not suppress exceptions
// Stable since 1.27.0
pub const _MM_FROUND_NINT: i32 = 0x00;

/// round down and do not suppress exceptions
// Stable since 1.27.0
pub const _MM_FROUND_FLOOR: i32 = 1i32;

/// round up and do not suppress exceptions
// Stable since 1.27.0
pub const _MM_FROUND_CEIL: i32 = 2i32;
```

```rust
/// truncate and do not suppress exceptions
// Stable since 1.27.0
pub const _MM_FROUND_TRUNC: i32 = 3i32;

/// use MXCSR.RC and do not suppress exceptions; see
/// `vendor::_MM_SET_ROUNDING_MODE`
// Stable since 1.27.0
pub const _MM_FROUND_RINT: i32 = 4i32;

/// use MXCSR.RC and suppress exceptions; see `vendor::_MM_SET_ROUNDING_MODE`
// Stable since 1.27.0
pub const _MM_FROUND_NEARBYINT: i32 = 12i32;
```

Source: [`sse41.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse41.rs#L12).
