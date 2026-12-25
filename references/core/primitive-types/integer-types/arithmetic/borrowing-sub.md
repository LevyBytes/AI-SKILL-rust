# Integer types: `borrowing_sub` with a borrow bit in and a borrow or overflow flag out

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

For the signed types:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn borrowing_sub(self, rhs: Self, borrow: bool) -> (Self, bool)
```

`impl i64`. Nightly-only: `signed_bigint_helpers`.

Calculates `self` &minus; `rhs` &minus; `borrow` and checks for
overflow.

Performs "ternary subtraction" by subtracting both an integer
operand and a borrow-in bit from `self`, and returns a tuple of the
difference along with a boolean indicating whether an arithmetic
overflow would occur. On overflow, the wrapped value is returned.

This allows chaining together multiple subtractions to create a
wider subtraction, and can be useful for bignum subtraction. This
method should only be used for the most significant word; for the
less significant words the unsigned method
[`u64::borrowing_sub`](borrowing-sub.md)
should be used.

The output boolean returned by this method is *not* a borrow flag,
and should *not* be subtracted from a more significant word.

If overflow occurred, the wrapped value is returned (negative if overflowed
above [`MAX`](../max.md#max), non-negative if below [`MIN`](../min.md#min)).

If the input borrow is false, this method is equivalent to
[`overflowing_sub`](checked-sub-and-overflowing-sub.md#overflowing_sub).

For the unsigned types:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub fn borrowing_sub(self, rhs: Self, borrow: bool) -> (Self, bool)
```

`impl u64`. Stable since 1.91.0; const is nightly-only: `const_unsigned_bigint_helpers`.

Calculates `self` &minus; `rhs` &minus; `borrow` and returns a tuple
containing the difference and the output borrow.

Performs "ternary subtraction" by subtracting both an integer
operand and a borrow-in bit from `self`, and returns an output
integer and a borrow-out bit. This allows chaining together multiple
subtractions to create a wider subtraction, and can be useful for
bignum subtraction.

## Examples

For `i64` and `isize`:

```rust
#![feature(signed_bigint_helpers)]
// Only the most significant word is signed.
//
//    6    8    (a = 6 × 2^64 + 8)
// - -5    9    (b = -5 × 2^64 + 9)
// ---------
//   10  MAX    (diff = 10 × 2^64 + 2^64 - 1)

let (a1, a0): (i64, u64) = (6, 8);
let (b1, b0): (i64, u64) = (-5, 9);
let borrow0 = false;

// u64::borrowing_sub for the less significant words
let (diff0, borrow1) = a0.borrowing_sub(b0, borrow0);
assert_eq!(borrow1, true);

// i64::borrowing_sub for the most significant word
let (diff1, overflow) = a1.borrowing_sub(b1, borrow1);
assert_eq!(overflow, false);

assert_eq!((diff1, diff0), (10, u64::MAX));
```

Examples for other types: [`i8`, `i16` and `i32`](borrowing-sub-examples-i8-to-i32.md), [`i128`](borrowing-sub-examples-i128.md), [`u8`, `u16`, `u32`, `u64` and `usize`](borrowing-sub-examples-u8-to-usize.md), [`u128`](borrowing-sub-examples-u128.md).

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
