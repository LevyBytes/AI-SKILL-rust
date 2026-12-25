# Integer types: `wrapping_shr`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `wrapping_shr`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn wrapping_shr(self, rhs: u32) -> Self
```

`impl i64`. Stable since 1.2.0; const since 1.32.0.

For the signed types:

Panic-free bitwise shift-right; yields `self >> mask(rhs)`, where `mask`
removes any high-order bits of `rhs` that would cause the shift to exceed the bitwidth of the type.

For the unsigned types:

Panic-free bitwise shift-right; yields `self >> mask(rhs)`,
where `mask` removes any high-order bits of `rhs` that
would cause the shift to exceed the bitwidth of the type.

For all these types:

Beware that, unlike most other `wrapping_*` methods on integers, this
does *not* give the same result as doing the shift in infinite precision
then truncating as needed. Instead, the behaviour of this method matches what shift instructions
do on many processors, and is what the `>>` operator does when overflow
checks are disabled, but numerically it's weird.  Consider, instead,
using [`Self::unbounded_shr`](unbounded-shr.md#unbounded_shr) which has nicer behaviour.

For the signed types:

Note that this is *not* the same as a rotate-right; the RHS of a wrapping shift-right is restricted
to the range of the type, rather than the bits shifted out of the LHS being returned to the other
end. The primitive integer types all implement a [`rotate_right`](../bit-operations/rotate-left-and-rotate-right.md#rotate_right) function,
which may be what you want instead.

For the unsigned types:

Note that this is *not* the same as a rotate-right; the
RHS of a wrapping shift-right is restricted to the range
of the type, rather than the bits shifted out of the LHS
being returned to the other end. The primitive integer
types all implement a [`rotate_right`](../bit-operations/rotate-left-and-rotate-right.md#rotate_right) function,
which may be what you want instead.

### Examples

For `i64` and `isize`:

```rust
assert_eq!((-128_i64).wrapping_shr(7), -1);
assert_eq!(42_i64.wrapping_shr(64), 42);
assert_eq!(42_i64.wrapping_shr(1).wrapping_shr(63), 0);
assert_eq!((-128_i16).wrapping_shr(64), -128);
assert_eq!(10_i64.wrapping_shr(1025), 5);
```

Examples for other types: [`i8`, `i16`, `i32` and `i128`](wrapping-shr-examples-i8-to-i128.md), [`u8`, `u16`, `u32`, `u64`, `u128` and `usize`](wrapping-shr-examples-u8-to-usize.md).

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
