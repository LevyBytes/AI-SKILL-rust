# Signed integer types: adding an unsigned integer with `checked_add_unsigned` and `overflowing_add_unsigned`

Written out for `i64`; every other signed type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `checked_add_unsigned`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn checked_add_unsigned(self, rhs: u64) -> Option<Self>
```

`impl i64`. Stable since 1.66.0; const since 1.66.0.

Checked addition with an unsigned integer. Computes `self + rhs`,
returning `None` if overflow occurred.

### Examples

```rust
assert_eq!(1i64.checked_add_unsigned(2), Some(3));
assert_eq!((i64::MAX - 2).checked_add_unsigned(3), None);
```

## `overflowing_add_unsigned`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn overflowing_add_unsigned(self, rhs: u64) -> (Self, bool)
```

`impl i64`. Stable since 1.66.0; const since 1.66.0.

Calculates `self` + `rhs` with an unsigned `rhs`.

[The returned tuple: the sum, and whether it overflowed](checked-add-and-overflowing-add.md#overflowing_add).

### Examples

```rust
assert_eq!(1i64.overflowing_add_unsigned(2), (3, false));
assert_eq!((i64::MIN).overflowing_add_unsigned(u64::MAX), (i64::MAX, false));
assert_eq!((i64::MAX - 2).overflowing_add_unsigned(3), (i64::MIN, true));
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
