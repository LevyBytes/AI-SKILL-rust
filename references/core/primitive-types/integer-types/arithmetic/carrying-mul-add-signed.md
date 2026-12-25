# Integer types: `carrying_mul_add`, signed types

Written out for `i64`; every other signed type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `carrying_mul_add`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn carrying_mul_add(self, rhs: Self, carry: Self, add: Self) -> (u64, Self)
```

`impl i64`. Nightly-only: `signed_bigint_helpers`; const is nightly-only: `signed_bigint_helpers`.

Calculates the "full multiplication" `self * rhs + carry + add`
without the possibility to overflow.

This returns the low-order (wrapping) bits and the high-order (overflow) bits
of the result as two separate values, in that order.

[Chaining these multiplications into big integers](carrying-mul-u8.md#carrying_mul).

If you only need one `carry`, then you can use [`Self::carrying_mul`](carrying-mul-signed.md#carrying_mul) instead.

### Examples

Please note that this example is shared among integer types, which is why `i32` is used.

```rust
#![feature(signed_bigint_helpers)]
assert_eq!(5i32.carrying_mul_add(-2, 0, 0), (4294967286, -1));
assert_eq!(5i32.carrying_mul_add(-2, 10, 10), (10, 0));
assert_eq!(1_000_000_000i32.carrying_mul_add(-10, 0, 0), (2884901888, -3));
assert_eq!(1_000_000_000i32.carrying_mul_add(-10, 10, 10), (2884901908, -3));
assert_eq!(i64::MAX.carrying_mul_add(i64::MAX, i64::MAX, i64::MAX), (u64::MAX, i64::MAX / 2));
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L404).
