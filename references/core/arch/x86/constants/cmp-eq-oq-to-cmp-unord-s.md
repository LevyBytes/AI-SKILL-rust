# Float compare predicates `0x00` to `0x13`: `_CMP_EQ_OQ` to `_CMP_UNORD_S`

Constants of `std::arch::x86` and `x86_64`. Stable since 1.89.0 unless an entry says otherwise.

## `_CMP_*` constants

```rust
/// Equal (ordered, non-signaling)
// Stable since 1.27.0
pub const _CMP_EQ_OQ: i32 = 0x00;

/// Less-than (ordered, signaling)
// Stable since 1.27.0
pub const _CMP_LT_OS: i32 = 0x01;

/// Less-than-or-equal (ordered, signaling)
// Stable since 1.27.0
pub const _CMP_LE_OS: i32 = 0x02;

/// Unordered (non-signaling)
// Stable since 1.27.0
pub const _CMP_UNORD_Q: i32 = 0x03;

/// Not-equal (unordered, non-signaling)
// Stable since 1.27.0
pub const _CMP_NEQ_UQ: i32 = 0x04;

/// Not-less-than (unordered, signaling)
// Stable since 1.27.0
pub const _CMP_NLT_US: i32 = 0x05;

/// Not-less-than-or-equal (unordered, signaling)
// Stable since 1.27.0
pub const _CMP_NLE_US: i32 = 0x06;

/// Ordered (non-signaling)
// Stable since 1.27.0
pub const _CMP_ORD_Q: i32 = 0x07;

/// Equal (unordered, non-signaling)
// Stable since 1.27.0
pub const _CMP_EQ_UQ: i32 = 0x08;

/// Not-greater-than-or-equal (unordered, signaling)
// Stable since 1.27.0
pub const _CMP_NGE_US: i32 = 0x09;
```

```rust
/// Not-greater-than (unordered, signaling)
// Stable since 1.27.0
pub const _CMP_NGT_US: i32 = 0x0a;

/// False (ordered, non-signaling)
// Stable since 1.27.0
pub const _CMP_FALSE_OQ: i32 = 0x0b;

/// Not-equal (ordered, non-signaling)
// Stable since 1.27.0
pub const _CMP_NEQ_OQ: i32 = 0x0c;

/// Greater-than-or-equal (ordered, signaling)
// Stable since 1.27.0
pub const _CMP_GE_OS: i32 = 0x0d;

/// Greater-than (ordered, signaling)
// Stable since 1.27.0
pub const _CMP_GT_OS: i32 = 0x0e;

/// True (unordered, non-signaling)
// Stable since 1.27.0
pub const _CMP_TRUE_UQ: i32 = 0x0f;

/// Equal (ordered, signaling)
// Stable since 1.27.0
pub const _CMP_EQ_OS: i32 = 0x10;

/// Less-than (ordered, non-signaling)
// Stable since 1.27.0
pub const _CMP_LT_OQ: i32 = 0x11;

/// Less-than-or-equal (ordered, non-signaling)
// Stable since 1.27.0
pub const _CMP_LE_OQ: i32 = 0x12;

/// Unordered (signaling)
// Stable since 1.27.0
pub const _CMP_UNORD_S: i32 = 0x13;
```

Source: [`avx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx.rs#L719).
