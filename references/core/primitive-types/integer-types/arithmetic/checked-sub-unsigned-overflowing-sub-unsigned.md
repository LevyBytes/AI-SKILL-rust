# Signed integer types: subtracting an unsigned integer with `checked_sub_unsigned` and `overflowing_sub_unsigned`

Written out for `i64`; every other signed type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `checked_sub_unsigned`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn checked_sub_unsigned(self, rhs: u64) -> Option<Self>
```

`impl i64`. Stable since 1.66.0; const since 1.66.0.

Checked subtraction with an unsigned integer. Computes `self - rhs`,
returning `None` if overflow occurred.

### Examples

```rust
assert_eq!(1i64.checked_sub_unsigned(2), Some(-1));
assert_eq!((i64::MIN + 2).checked_sub_unsigned(3), None);
```

## `overflowing_sub_unsigned`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn overflowing_sub_unsigned(self, rhs: u64) -> (Self, bool)
```

`impl i64`. Stable since 1.66.0; const since 1.66.0.

Calculates `self` - `rhs` with an unsigned `rhs`.

[The returned tuple: the difference, and whether it overflowed](checked-sub-and-overflowing-sub.md#overflowing_sub).

### Examples

```rust
assert_eq!(1i64.overflowing_sub_unsigned(2), (-1, false));
assert_eq!((i64::MAX).overflowing_sub_unsigned(u64::MAX), (i64::MIN, false));
assert_eq!((i64::MIN + 2).overflowing_sub_unsigned(3), (i64::MAX, true));
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
