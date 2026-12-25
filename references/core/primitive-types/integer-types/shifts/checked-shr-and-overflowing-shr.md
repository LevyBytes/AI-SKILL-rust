# Integer types: right shift that reports a too large amount with `checked_shr` and `overflowing_shr`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `checked_shr`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn checked_shr(self, rhs: u32) -> Option<Self>
```

`impl i64`. Stable since 1.7.0; const since 1.47.0.

For the signed types:

Checked shift right. Computes `self >> rhs`, returning `None` if `rhs` is
larger than or equal to the number of bits in `self`.

For the unsigned types:

Checked shift right. Computes `self >> rhs`, returning `None`
if `rhs` is larger than or equal to the number of bits in `self`.

### Examples

For the signed types:

```rust
assert_eq!(0x10i64.checked_shr(4), Some(0x1));
assert_eq!(0x10i64.checked_shr(128), None);
```

For the unsigned types:

```rust
assert_eq!(0x10u64.checked_shr(4), Some(0x1));
assert_eq!(0x10u64.checked_shr(129), None);
```

## `overflowing_shr`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn overflowing_shr(self, rhs: u32) -> (Self, bool)
```

`impl i64`. Stable since 1.7.0; const since 1.32.0.

Shifts self right by `rhs` bits.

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

For the signed types:

```rust
assert_eq!(0x10i64.overflowing_shr(4), (0x1, false));
assert_eq!(0x10i32.overflowing_shr(36), (0x1, true));
```

For the unsigned types:

```rust
assert_eq!(0x10u64.overflowing_shr(4), (0x1, false));
assert_eq!(0x10u64.overflowing_shr(132), (0x1, true));
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
