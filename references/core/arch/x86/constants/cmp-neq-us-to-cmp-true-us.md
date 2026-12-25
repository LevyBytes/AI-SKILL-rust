# Float compare predicates `0x14` to `0x1f`: `_CMP_NEQ_US` to `_CMP_TRUE_US`

Constants of `std::arch::x86` and `x86_64`. Stable since 1.89.0 unless an entry says otherwise.

## `_CMP_*` constants

```rust
/// Not-equal (unordered, signaling)
// Stable since 1.27.0
pub const _CMP_NEQ_US: i32 = 0x14;

/// Not-less-than (unordered, non-signaling)
// Stable since 1.27.0
pub const _CMP_NLT_UQ: i32 = 0x15;

/// Not-less-than-or-equal (unordered, non-signaling)
// Stable since 1.27.0
pub const _CMP_NLE_UQ: i32 = 0x16;

/// Ordered (signaling)
// Stable since 1.27.0
pub const _CMP_ORD_S: i32 = 0x17;

/// Equal (unordered, signaling)
// Stable since 1.27.0
pub const _CMP_EQ_US: i32 = 0x18;

/// Not-greater-than-or-equal (unordered, non-signaling)
// Stable since 1.27.0
pub const _CMP_NGE_UQ: i32 = 0x19;

/// Not-greater-than (unordered, non-signaling)
// Stable since 1.27.0
pub const _CMP_NGT_UQ: i32 = 0x1a;

/// False (ordered, signaling)
// Stable since 1.27.0
pub const _CMP_FALSE_OS: i32 = 0x1b;

/// Not-equal (ordered, signaling)
// Stable since 1.27.0
pub const _CMP_NEQ_OS: i32 = 0x1c;

/// Greater-than-or-equal (ordered, non-signaling)
// Stable since 1.27.0
pub const _CMP_GE_OQ: i32 = 0x1d;
```

```rust
/// Greater-than (ordered, non-signaling)
// Stable since 1.27.0
pub const _CMP_GT_OQ: i32 = 0x1e;

/// True (unordered, signaling)
// Stable since 1.27.0
pub const _CMP_TRUE_US: i32 = 0x1f;
```

Source: [`avx.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx.rs#L779).
