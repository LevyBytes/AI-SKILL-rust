# Unsigned integer types: adding a signed integer with `checked_add_signed` and `overflowing_add_signed`

Written out for `u64`; every other unsigned type reads its own name there. A line that names types limits what follows to them.

`i64` stands for the signed type of the same size.

## `checked_add_signed`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn checked_add_signed(self, rhs: i64) -> Option<Self>
```

`impl u64`. Stable since 1.66.0; const since 1.66.0.

Checked addition with a signed integer. Computes `self + rhs`,
returning `None` if overflow occurred.

### Examples

```rust
assert_eq!(1u64.checked_add_signed(2), Some(3));
assert_eq!(1u64.checked_add_signed(-2), None);
assert_eq!((u64::MAX - 2).checked_add_signed(3), None);
```

## `overflowing_add_signed`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn overflowing_add_signed(self, rhs: i64) -> (Self, bool)
```

`impl u64`. Stable since 1.66.0; const since 1.66.0.

Calculates `self` + `rhs` with a signed `rhs`.

[The returned tuple: the sum, and whether it overflowed](checked-add-and-overflowing-add.md#overflowing_add).

### Examples

```rust
assert_eq!(1u64.overflowing_add_signed(2), (3, false));
assert_eq!(1u64.overflowing_add_signed(-2), (u64::MAX, true));
assert_eq!((u64::MAX - 2).overflowing_add_signed(4), (1, true));
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L590).
