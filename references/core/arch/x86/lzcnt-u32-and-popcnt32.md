# Counting bits with `_lzcnt_u32` and `_popcnt32`

LZCNT and POPCNT intrinsics, `std::arch::x86` and `x86_64`. Stable since 1.27.0; const is nightly-only: `stdarch_const_x86`.

## `lzcnt_u32`

```rust
/// Counts the leading most significant zero bits.
///
/// When the operand is zero, it returns its size in bits.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_lzcnt_u32)
#[target_feature(enable = "lzcnt")]
pub fn _lzcnt_u32(x: u32) -> u32;
```

## `popcnt32`

```rust
/// Counts the bits that are set.
///
/// [Intel's documentation](https://www.intel.com/content/www/us/en/docs/intrinsics-guide/index.html#text=_popcnt32)
#[target_feature(enable = "popcnt")]
pub fn _popcnt32(x: i32) -> i32;
```

Source: [`abm.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/abm.rs#L33).
