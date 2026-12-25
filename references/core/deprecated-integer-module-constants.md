# Deprecated integer modules `i8` to `usize`: `MIN` and `MAX`

```rust
pub const MIN: i8 = i8::MIN; // -128i8
pub const MAX: i8 = i8::MAX; // 127i8
pub const MIN: i16 = i16::MIN; // -32_768i16
pub const MAX: i16 = i16::MAX; // 32_767i16
pub const MIN: i32 = i32::MIN; // -2_147_483_648i32
pub const MAX: i32 = i32::MAX; // 2_147_483_647i32
pub const MIN: i64 = i64::MIN; // -9_223_372_036_854_775_808i64
pub const MAX: i64 = i64::MAX; // 9_223_372_036_854_775_807i64
pub const MIN: i128 = i128::MIN; // -170_141_183_460_469_231_731_687_303_715_884_105_728i128
pub const MAX: i128 = i128::MAX; // 170_141_183_460_469_231_731_687_303_715_884_105_727i128
pub const MIN: isize = isize::MIN; // -9_223_372_036_854_775_808isize
pub const MAX: isize = isize::MAX; // 9_223_372_036_854_775_807isize
pub const MIN: u8 = u8::MIN; // 0u8
pub const MAX: u8 = u8::MAX; // 255u8
pub const MIN: u16 = u16::MIN; // 0u16
pub const MAX: u16 = u16::MAX; // 65_535u16
pub const MIN: u32 = u32::MIN; // 0u32
pub const MAX: u32 = u32::MAX; // 4_294_967_295u32
pub const MIN: u64 = u64::MIN; // 0u64
pub const MAX: u64 = u64::MAX; // 18_446_744_073_709_551_615u64
pub const MIN: u128 = u128::MIN; // 0u128
pub const MAX: u128 = u128::MAX; // 340_282_366_920_938_463_463_374_607_431_768_211_455u128
pub const MIN: usize = usize::MIN; // 0usize
pub const MAX: usize = usize::MAX; // 18_446_744_073_709_551_615usize
```

Constants of the modules `std::i8` to `std::usize`, also `core::i8` to `core::usize`. Stable since 1.6.0. Deprecated since 1.99.0: replaced by the MIN associated constant on this type.

Each is a redundant constants module for the primitive type of its name. New code should use the associated constants directly on the primitive type.

The smallest value that can be represented by this integer type. Use `i8::MIN` instead.

## Examples

```rust
// deprecated way
let min = std::i8::MIN;

// intended way
let min = i8::MIN;
```

Source: [`int_macros.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/shells/int_macros.rs).
