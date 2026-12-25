# Integer types: distance between two values with `abs_diff` and `checked_signed_diff`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `abs_diff`

For the signed types:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn abs_diff(self, other: Self) -> u64
```

`impl i64`. Stable since 1.60.0; const since 1.60.0.

Computes the absolute difference between `self` and `other`.

This function always returns the correct answer without overflow or
panics by returning an unsigned integer.

For the unsigned types:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn abs_diff(self, other: Self) -> Self
```

`impl u64`. Stable since 1.60.0; const since 1.60.0.

Computes the absolute difference between `self` and `other`.

### Examples

For the signed types:

```rust
assert_eq!(100i64.abs_diff(80), 20u64);
assert_eq!(100i64.abs_diff(110), 10u64);
assert_eq!((-100i64).abs_diff(80), 180u64);
assert_eq!((-100i64).abs_diff(-120), 20u64);
assert_eq!(i64::MIN.abs_diff(i64::MAX), u64::MAX);
```

For the unsigned types:

```rust
assert_eq!(100u64.abs_diff(80), 20u64);
assert_eq!(100u64.abs_diff(110), 10u64);
```

## `checked_signed_diff`

For the unsigned types:

```rust
pub const fn checked_signed_diff(self, rhs: Self) -> Option<i64>
```

`impl u64`. Stable since 1.91.0; const since 1.91.0.

For `u8`, `u16`, `u32`, `u64` and `usize`:

Checked integer subtraction. Computes `self - rhs` and checks if the result fits into an [`i64`](../signed-types.md), returning `None` if overflow occurred.

For `u128`:

Checked integer subtraction. Computes `self - rhs` and checks if the result fits into an [`i128`](../c-abi-compatibility.md), returning `None` if overflow occurred.

### Examples

For the unsigned types:

```rust
assert_eq!(10u64.checked_signed_diff(2), Some(8));
assert_eq!(2u64.checked_signed_diff(10), Some(-8));
assert_eq!(u64::MAX.checked_signed_diff(i64::MAX as u64), None);
assert_eq!((i64::MAX as u64).checked_signed_diff(u64::MAX), Some(i64::MIN));
assert_eq!((i64::MAX as u64 + 1).checked_signed_diff(0), None);
assert_eq!(u64::MAX.checked_signed_diff(u64::MAX), Some(0));
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
