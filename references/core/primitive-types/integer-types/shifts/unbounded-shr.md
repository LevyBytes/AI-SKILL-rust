# Integer types: `unbounded_shr`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `unbounded_shr`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn unbounded_shr(self, rhs: u32) -> i64
```

`impl i64`. Stable since 1.87.0; const since 1.87.0.

Unbounded shift right. Computes `self >> rhs`, without bounding the value of `rhs`.

For the signed types:

If `rhs` is larger or equal to the number of bits in `self`,
the entire value is shifted out, which yields `0` for a positive number,
and `-1` for a negative number.

For the unsigned types:

If `rhs` is larger or equal to the number of bits in `self`,
the entire value is shifted out, and `0` is returned.

### Examples

For `i64` and `isize`:

```rust
assert_eq!(0x10_i64.unbounded_shr(4), 0x1);
assert_eq!(0x10_i64.unbounded_shr(129), 0);
assert_eq!(i64::MIN.unbounded_shr(129), -1);
assert_eq!(0b1010_i64.unbounded_shr(0), 0b1010);
assert_eq!(0b1010_i64.unbounded_shr(1), 0b101);
assert_eq!(0b1010_i64.unbounded_shr(2), 0b10);
assert_eq!(42_i64.unbounded_shr(64), 0);
assert_eq!(42_i64.unbounded_shr(1).unbounded_shr(63), 0);
assert_eq!((-13_i64).unbounded_shr(64), -1);
assert_eq!((-13_i64).unbounded_shr(1).unbounded_shr(63), -1);
```

Examples for other types: [`i8`, `i16`, `i32` and `i128`](unbounded-shr-examples-i8-to-i128.md), [`u8`, `u16` and `u32`](unbounded-shr-examples-u8-to-u32.md), [`u64`, `u128` and `usize`](unbounded-shr-examples-u64-to-usize.md).

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
