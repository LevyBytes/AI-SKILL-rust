# Integer types: left shift that reports a too large amount with `checked_shl` and `overflowing_shl`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `checked_shl`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn checked_shl(self, rhs: u32) -> Option<Self>
```

`impl i64`. Stable since 1.7.0; const since 1.47.0.

For the signed types:

Checked shift left. Computes `self << rhs`, returning `None` if `rhs` is larger
than or equal to the number of bits in `self`.

For the unsigned types:

Checked shift left. Computes `self << rhs`, returning `None`
if `rhs` is larger than or equal to the number of bits in `self`.

### Examples

For `i64` and `isize`:

```rust
assert_eq!(0x1i64.checked_shl(4), Some(0x10));
assert_eq!(0x1i64.checked_shl(129), None);
assert_eq!(0x10i64.checked_shl(63), Some(0));
```

## `overflowing_shl`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn overflowing_shl(self, rhs: u32) -> (Self, bool)
```

`impl i64`. Stable since 1.7.0; const since 1.32.0.

Shifts self left by `rhs` bits.

For the signed types:

Returns a tuple of the shifted version of self along with a boolean indicating whether the shift
value was larger than or equal to the number of bits. If the shift value is too large, then value is
masked (N-1) where N is the number of bits, and this value is then used to perform the shift.

For the unsigned types:

Returns a tuple of the shifted version of self along with a boolean
indicating whether the shift value was larger than or equal to the
number of bits. If the shift value is too large, then value is
masked (N-1) where N is the number of bits, and this value is then
used to perform the shift.

### Examples

For `i64` and `isize`:

```rust
assert_eq!(0x1i64.overflowing_shl(4), (0x10, false));
assert_eq!(0x1i32.overflowing_shl(36), (0x10, true));
assert_eq!(0x10i64.overflowing_shl(63), (0, false));
```

Examples for other types: [`i8`, `i16`, `i32` and `i128`](checked-shl-and-overflowing-shl-examples-i8-to-i128.md), [`u8`, `u16`, `u32`, `u64`, `u128` and `usize`](checked-shl-and-overflowing-shl-examples-u8-to-usize.md).

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
