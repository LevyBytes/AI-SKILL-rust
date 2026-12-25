# Unsigned integer types: `carryless_mul`

Written out for `u64`; every other unsigned type reads its own name there. A line that names types limits what follows to them.

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn carryless_mul(self, rhs: Self) -> Self
```

`impl u64`. Nightly-only: `uint_carryless_mul`; const is nightly-only: `uint_carryless_mul`.

Performs a carry-less multiplication, returning the lower bits.

This operation is similar to long multiplication in base 2, except that exclusive or is
used instead of addition. The implementation is equivalent to:

```rust,no_run
pub fn carryless_mul(lhs: u64, rhs: u64) -> u64{
    let mut retval = 0;
    for i in 0..u64::BITS {
        if (rhs >> i) & 1 != 0 {
            // long multiplication would use +=
            retval ^= lhs << i;
        }
    }
    retval
}
```

The actual implementation is more efficient, and on some platforms lowers directly to a
dedicated instruction.

## Uses

Carryless multiplication can be used to turn a bitmask of quote characters into a
bit mask of characters surrounded by quotes:

```rust,no_run
r#"abc xxx "foobar" zzz "a"!"#; // input string
 0b0000000010000001000001010; // quote_mask
 0b0000000001111110000000100; // quote_mask.carryless_mul(!0) & !quote_mask
```

Another use is in cryptography, where carryless multiplication allows for efficient
implementations of polynomial multiplication in `GF(2)[X]`, the polynomial ring
over `GF(2)`.

## Examples

For `u64`:

```rust
#![feature(uint_carryless_mul)]

let a = 0x7890123456789012u64;
let b = 0xdd358416f52ecd34u64;

assert_eq!(a.carryless_mul(b), 0x0a6299579b980928);
```

Examples for [`u8`, `u16`, `u32`, `u128` and `usize`](carryless-mul-examples.md).

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L590).
