# Integer types: left shift by any amount with `wrapping_shl` and `unbounded_shl`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `wrapping_shl`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn wrapping_shl(self, rhs: u32) -> Self
```

`impl i64`. Stable since 1.2.0; const since 1.32.0.

For the signed types:

Panic-free bitwise shift-left; yields `self << mask(rhs)`, where `mask` removes
any high-order bits of `rhs` that would cause the shift to exceed the bitwidth of the type.

For the unsigned types:

Panic-free bitwise shift-left; yields `self << mask(rhs)`,
where `mask` removes any high-order bits of `rhs` that
would cause the shift to exceed the bitwidth of the type.

For all these types:

Beware that, unlike most other `wrapping_*` methods on integers, this
does *not* give the same result as doing the shift in infinite precision
then truncating as needed. Instead, the behaviour of this method matches what shift instructions
do on many processors, and is what the `<<` operator does when overflow
checks are disabled, but numerically it's weird.  Consider, instead,
using [`Self::unbounded_shl`](#unbounded_shl) which has nicer behaviour.

For the signed types:

Note that this is *not* the same as a rotate-left; the RHS of a wrapping shift-left is restricted to
the range of the type, rather than the bits shifted out of the LHS being returned to the other end.
The primitive integer types all implement a [`rotate_left`](../bit-operations/rotate-left-and-rotate-right.md#rotate_left) function,
which may be what you want instead.

For the unsigned types:

Note that this is *not* the same as a rotate-left; the
RHS of a wrapping shift-left is restricted to the range
of the type, rather than the bits shifted out of the LHS
being returned to the other end. The primitive integer
types all implement a [`rotate_left`](../bit-operations/rotate-left-and-rotate-right.md#rotate_left) function,
which may be what you want instead.

### Examples

For `i64` and `isize`:

```rust
assert_eq!((-1_i64).wrapping_shl(7), -128);
assert_eq!(42_i64.wrapping_shl(64), 42);
assert_eq!(42_i64.wrapping_shl(1).wrapping_shl(63), 0);
assert_eq!((-1_i64).wrapping_shl(128), -1);
assert_eq!(5_i64.wrapping_shl(1025), 10);
```

## `unbounded_shl`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn unbounded_shl(self, rhs: u32) -> i64
```

`impl i64`. Stable since 1.87.0; const since 1.87.0.

Unbounded shift left. Computes `self << rhs`, without bounding the value of `rhs`.

If `rhs` is larger or equal to the number of bits in `self`,
the entire value is shifted out, and `0` is returned.

### Examples

For `i64` and `isize`:

```rust
assert_eq!(0x1_i64.unbounded_shl(4), 0x10);
assert_eq!(0x1_i64.unbounded_shl(129), 0);
assert_eq!(0b101_i64.unbounded_shl(0), 0b101);
assert_eq!(0b101_i64.unbounded_shl(1), 0b1010);
assert_eq!(0b101_i64.unbounded_shl(2), 0b10100);
assert_eq!(42_i64.unbounded_shl(64), 0);
assert_eq!(42_i64.unbounded_shl(1).unbounded_shl(63), 0);
assert_eq!((-13_i64).unbounded_shl(64), 0);
assert_eq!((-13_i64).unbounded_shl(1).unbounded_shl(63), 0);
```

Examples for other types: [`i8`, `i16`, `i32` and `i128`](wrapping-shl-and-unbounded-shl-examples-i8-to-i128.md), [`i128`](wrapping-shl-and-unbounded-shl-examples-i128.md), [`u8` and `u16`](wrapping-shl-and-unbounded-shl-examples-u8-to-u16.md), [`u32`, `u64` and `usize`](wrapping-shl-and-unbounded-shl-examples-u32-to-usize.md), [`u128`](wrapping-shl-and-unbounded-shl-examples-u128.md).

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
