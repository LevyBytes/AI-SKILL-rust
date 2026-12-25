# Signed integer types: `carrying_add` with a carry bit in and an overflow flag out

Written out for `i64`; every other signed type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn carrying_add(self, rhs: Self, carry: bool) -> (Self, bool)
```

`impl i64`. Nightly-only: `signed_bigint_helpers`.

Calculates `self` + `rhs` + `carry` and checks for overflow.

Performs "ternary addition" of two integer operands and a carry-in
bit, and returns a tuple of the sum along with a boolean indicating
whether an arithmetic overflow would occur. On overflow, the wrapped
value is returned.

This allows chaining together multiple additions to create a wider
addition, and can be useful for bignum addition. This method should
only be used for the most significant word; for the less significant
words the unsigned method
[`u64::carrying_add`](carrying-add-unsigned.md)
should be used.

The output boolean returned by this method is *not* a carry flag,
and should *not* be added to a more significant word.

If overflow occurred, the wrapped value is returned (negative if overflowed
above [`MAX`](../max.md#max), non-negative if below [`MIN`](../min.md#min)).

If the input carry is false, this method is equivalent to
[`overflowing_add`](checked-add-and-overflowing-add.md#overflowing_add).

## Examples

For `i64` and `isize`:

```rust
#![feature(signed_bigint_helpers)]
// Only the most significant word is signed.
//
//   10  MAX    (a = 10 × 2^64 + 2^64 - 1)
// + -5    9    (b = -5 × 2^64 + 9)
// ---------
//    6    8    (sum = 6 × 2^64 + 8)

let (a1, a0): (i64, u64) = (10, u64::MAX);
let (b1, b0): (i64, u64) = (-5, 9);
let carry0 = false;

// u64::carrying_add for the less significant words
let (sum0, carry1) = a0.carrying_add(b0, carry0);
assert_eq!(carry1, true);

// i64::carrying_add for the most significant word
let (sum1, overflow) = a1.carrying_add(b1, carry1);
assert_eq!(overflow, false);

assert_eq!((sum1, sum0), (6, 8));
```

Examples for other types: [`i8`, `i16` and `i32`](carrying-add-signed-examples-i8-to-i32.md), [`i128`](carrying-add-signed-examples-i128.md).

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
