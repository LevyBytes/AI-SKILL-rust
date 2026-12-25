# `_SIDD_*` string compare controls

Constants of `std::arch::x86` and `x86_64`. Stable since 1.89.0 unless an entry says otherwise.

## `_SIDD_*` constants

```rust
/// String contains unsigned 8-bit characters *(Default)*
// Stable since 1.27.0
pub const _SIDD_UBYTE_OPS: i32 = 0b0000_0000;

/// String contains unsigned 16-bit characters
// Stable since 1.27.0
pub const _SIDD_UWORD_OPS: i32 = 0b0000_0001;

/// String contains signed 8-bit characters
// Stable since 1.27.0
pub const _SIDD_SBYTE_OPS: i32 = 0b0000_0010;

/// String contains unsigned 16-bit characters
// Stable since 1.27.0
pub const _SIDD_SWORD_OPS: i32 = 0b0000_0011;

/// For each character in `a`, find if it is in `b` *(Default)*
// Stable since 1.27.0
pub const _SIDD_CMP_EQUAL_ANY: i32 = 0b0000_0000;

/// For each character in `a`, determine if
/// `b[0] <= c <= b[1] or b[1] <= c <= b[2]...`
// Stable since 1.27.0
pub const _SIDD_CMP_RANGES: i32 = 0b0000_0100;

/// The strings defined by `a` and `b` are equal
// Stable since 1.27.0
pub const _SIDD_CMP_EQUAL_EACH: i32 = 0b0000_1000;

/// Search for the defined substring in the target
// Stable since 1.27.0
pub const _SIDD_CMP_EQUAL_ORDERED: i32 = 0b0000_1100;

/// Do not negate results *(Default)*
// Stable since 1.27.0
pub const _SIDD_POSITIVE_POLARITY: i32 = 0b0000_0000;

/// Negates results
// Stable since 1.27.0
pub const _SIDD_NEGATIVE_POLARITY: i32 = 0b0001_0000;
```

```rust
/// Do not negate results before the end of the string
// Stable since 1.27.0
pub const _SIDD_MASKED_POSITIVE_POLARITY: i32 = 0b0010_0000;

/// Negates results only before the end of the string
// Stable since 1.27.0
pub const _SIDD_MASKED_NEGATIVE_POLARITY: i32 = 0b0011_0000;

/// **Index only**: return the least significant bit *(Default)*
// Stable since 1.27.0
pub const _SIDD_LEAST_SIGNIFICANT: i32 = 0b0000_0000;

/// **Index only**: return the most significant bit
// Stable since 1.27.0
pub const _SIDD_MOST_SIGNIFICANT: i32 = 0b0100_0000;

/// **Mask only**: return the bit mask
// Stable since 1.27.0
pub const _SIDD_BIT_MASK: i32 = 0b0000_0000;

/// **Mask only**: return the byte mask
// Stable since 1.27.0
pub const _SIDD_UNIT_MASK: i32 = 0b0100_0000;
```

Source: [`sse42.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/sse42.rs#L15).
