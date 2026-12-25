# Integer types: `carrying_mul`, on `u8`

## `carrying_mul`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub fn carrying_mul(self, rhs: Self, carry: Self) -> (Self, Self)
```

`impl u8`. Stable since 1.91.0; const is nightly-only: `const_unsigned_bigint_helpers`.

Calculates the "full multiplication" `self * rhs + carry`
without the possibility to overflow.

This returns the low-order (wrapping) bits and the high-order (overflow) bits
of the result as two separate values, in that order.

Performs "long multiplication" which takes in an extra amount to add, and may return an
additional amount of overflow. This allows for chaining together multiple
multiplications to create "big integers" which represent larger values.

If you also need to add a value, then use [`Self::carrying_mul_add`](carrying-mul-add-unsigned.md#carrying_mul_add).

### Examples

Please note that this example is shared among integer types, which is why `u32` is used.

```rust
assert_eq!(5u32.carrying_mul(2, 0), (10, 0));
assert_eq!(5u32.carrying_mul(2, 10), (20, 0));
assert_eq!(1_000_000_000u32.carrying_mul(10, 0), (1410065408, 2));
assert_eq!(1_000_000_000u32.carrying_mul(10, 10), (1410065418, 2));
assert_eq!(u8::MAX.carrying_mul(u8::MAX, u8::MAX), (0, u8::MAX));
```

This is the core operation needed for scalar multiplication when
implementing it for wider-than-native types.

```rust
fn scalar_mul_eq(little_endian_digits: &mut Vec<u16>, multiplicand: u16) {
    let mut carry = 0;
    for d in little_endian_digits.iter_mut() {
        (*d, carry) = d.carrying_mul(multiplicand, carry);
    }
    if carry != 0 {
        little_endian_digits.push(carry);
    }
}

let mut v = vec![10, 20];
scalar_mul_eq(&mut v, 3);
assert_eq!(v, [30, 60]);

assert_eq!(0x87654321_u64 * 0xFEED, 0x86D3D159E38D);
let mut v = vec![0x4321, 0x8765];
scalar_mul_eq(&mut v, 0xFEED);
assert_eq!(v, [0xE38D, 0xD159, 0x86D3]);
```

If `carry` is zero, this is similar to [`overflowing_mul`](checked-mul-and-overflowing-mul.md#overflowing_mul),
except that it gives the value of the overflow instead of just whether one happened:

```rust
# #![allow(unused_features)]
#![feature(const_unsigned_bigint_helpers)]
let r = u8::carrying_mul(7, 13, 0);
assert_eq!((r.0, r.1 != 0), u8::overflowing_mul(7, 13));
let r = u8::carrying_mul(13, 42, 0);
assert_eq!((r.0, r.1 != 0), u8::overflowing_mul(13, 42));
```

The value of the first field in the returned tuple matches what you'd get
by combining the [`wrapping_mul`](saturating-mul-and-wrapping-mul.md#wrapping_mul) and
[`wrapping_add`](saturating-add-and-wrapping-add.md#wrapping_add) methods:

```rust
# #![allow(unused_features)]
#![feature(const_unsigned_bigint_helpers)]
assert_eq!(
    789_u16.carrying_mul(456, 123).0,
    789_u16.wrapping_mul(456).wrapping_add(123),
);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L590).
