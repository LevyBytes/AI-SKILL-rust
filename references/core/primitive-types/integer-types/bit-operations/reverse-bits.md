# Integer types: `reverse_bits`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn reverse_bits(self) -> Self
```

`impl i64`. Stable since 1.37.0; const since 1.37.0.

Reverses the order of bits in the integer. The least significant bit becomes the most significant bit,
                second least-significant bit becomes second most-significant bit, etc.

## Examples

For `i64`, `isize`, `u64` and `usize`:

```rust
let n = 0x1234567890123456i64;
let m = n.reverse_bits();

assert_eq!(m, 0x6a2c48091e6a2c48);
assert_eq!(0, 0i64.reverse_bits());
```

Examples for [`i8`, `i16`, `i32`, `i128`, `u8`, `u16`, `u32` and `u128`](reverse-bits-examples.md).

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
