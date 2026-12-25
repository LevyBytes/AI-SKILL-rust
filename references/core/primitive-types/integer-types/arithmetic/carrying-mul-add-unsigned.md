# Integer types: `carrying_mul_add`, unsigned types

Written out for `u64`; every other unsigned type reads its own name there. A line that names types limits what follows to them.

## `carrying_mul_add`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub fn carrying_mul_add(self, rhs: Self, carry: Self, add: Self) -> (Self, Self)
```

`impl u64`. Stable since 1.91.0; const is nightly-only: `const_unsigned_bigint_helpers`.

Calculates the "full multiplication" `self * rhs + carry + add`.

This returns the low-order (wrapping) bits and the high-order (overflow) bits
of the result as two separate values, in that order.

This cannot overflow, as the double-width result has exactly enough
space for the largest possible result. This is equivalent to how, in
decimal, 9 × 9 + 9 + 9 = 81 + 18 = 99 = 9×10⁰ + 9×10¹ = 10² - 1.

[Chaining these multiplications into big integers](carrying-mul-u8.md#carrying_mul).

If you don't need the `add` part, then you can use [`Self::carrying_mul`](carrying-mul-u64.md#carrying_mul) instead.

### Examples

Please note that this example is shared between integer types,
which explains why `u32` is used here.

```rust
assert_eq!(5u32.carrying_mul_add(2, 0, 0), (10, 0));
assert_eq!(5u32.carrying_mul_add(2, 10, 10), (30, 0));
assert_eq!(1_000_000_000u32.carrying_mul_add(10, 0, 0), (1410065408, 2));
assert_eq!(1_000_000_000u32.carrying_mul_add(10, 10, 10), (1410065428, 2));
assert_eq!(u64::MAX.carrying_mul_add(u64::MAX, u64::MAX, u64::MAX), (u64::MAX, u64::MAX));
```

This is the core per-digit operation for "grade school" O(n²) multiplication.

Please note that this example is shared between integer types,
using `u8` for simplicity of the demonstration.

```rust
fn quadratic_mul<const N: usize>(a: [u8; N], b: [u8; N]) -> [u8; N] {
    let mut out = [0; N];
    for j in 0..N {
        let mut carry = 0;
        for i in 0..(N - j) {
            (out[j + i], carry) = u8::carrying_mul_add(a[i], b[j], out[j + i], carry);
        }
    }
    out
}

// -1 * -1 == 1
assert_eq!(quadratic_mul([0xFF; 3], [0xFF; 3]), [1, 0, 0]);

assert_eq!(u32::wrapping_mul(0x9e3779b9, 0x7f4a7c15), 0xcffc982d);
assert_eq!(
    quadratic_mul(u32::to_le_bytes(0x9e3779b9), u32::to_le_bytes(0x7f4a7c15)),
    u32::to_le_bytes(0xcffc982d)
);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L590).
