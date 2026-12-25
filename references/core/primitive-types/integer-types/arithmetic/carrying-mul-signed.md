# Integer types: `carrying_mul`, signed types

Written out for `i64`; every other signed type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `carrying_mul`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn carrying_mul(self, rhs: Self, carry: Self) -> (u64, Self)
```

`impl i64`. Nightly-only: `signed_bigint_helpers`; const is nightly-only: `signed_bigint_helpers`.

Calculates the "full multiplication" `self * rhs + carry`
without the possibility to overflow.

This returns the low-order (wrapping) bits and the high-order (overflow) bits
of the result as two separate values, in that order.

[Chaining these multiplications into big integers](carrying-mul-u8.md#carrying_mul).

### Examples

Please note that this example is shared among integer types, which is why [`i32`](../signed-types.md) is used.

```rust
#![feature(signed_bigint_helpers)]
assert_eq!(5i32.carrying_mul(-2, 0), (4294967286, -1));
assert_eq!(5i32.carrying_mul(-2, 10), (0, 0));
assert_eq!(1_000_000_000i32.carrying_mul(-10, 0), (2884901888, -3));
assert_eq!(1_000_000_000i32.carrying_mul(-10, 10), (2884901898, -3));
assert_eq!(i64::MAX.carrying_mul(i64::MAX, i64::MAX), (i64::MAX.unsigned_abs() + 1, i64::MAX / 2));
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L404).
