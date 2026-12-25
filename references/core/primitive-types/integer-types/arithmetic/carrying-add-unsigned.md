# Unsigned integer types: `carrying_add` with a carry bit in and a carry bit out

Written out for `u64`; every other unsigned type reads its own name there. A line that names types limits what follows to them.

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub fn carrying_add(self, rhs: Self, carry: bool) -> (Self, bool)
```

`impl u64`. Stable since 1.91.0; const is nightly-only: `const_unsigned_bigint_helpers`.

Calculates `self` + `rhs` + `carry` and returns a tuple containing
the sum and the output carry (in that order).

Performs "ternary addition" of two integer operands and a carry-in
bit, and returns an output integer and a carry-out bit. This allows
chaining together multiple additions to create a wider addition, and
can be useful for bignum addition.

For `u8`:

This can be thought of as a 8-bit "full adder", in the electronics sense.

For `u16`:

This can be thought of as a 16-bit "full adder", in the electronics sense.

For `u32`:

This can be thought of as a 32-bit "full adder", in the electronics sense.

For `u64` and `usize`:

This can be thought of as a 64-bit "full adder", in the electronics sense.

For `u128`:

This can be thought of as a 128-bit "full adder", in the electronics sense.

For all these types:

If the input carry is false, this method is equivalent to
[`overflowing_add`](checked-add-and-overflowing-add.md#overflowing_add), and the output carry is
equal to the overflow flag. Note that although carry and overflow
flags are similar for unsigned integers, they are different for
signed integers.

## Examples

For `u64` and `usize`:

```rust
//    3  MAX    (a = 3 × 2^64 + 2^64 - 1)
// +  5    7    (b = 5 × 2^64 + 7)
// ---------
//    9    6    (sum = 9 × 2^64 + 6)

let (a1, a0): (u64, u64) = (3, u64::MAX);
let (b1, b0): (u64, u64) = (5, 7);
let carry0 = false;

let (sum0, carry1) = a0.carrying_add(b0, carry0);
assert_eq!(carry1, true);
let (sum1, carry2) = a1.carrying_add(b1, carry1);
assert_eq!(carry2, false);

assert_eq!((sum1, sum0), (9, 6));
```

Examples for [`u8`, `u16`, `u32` and `u128`](carrying-add-unsigned-examples.md).

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L590).
