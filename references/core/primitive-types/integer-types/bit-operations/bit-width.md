# Unsigned integer types: `bit_width`

Written out for `u64`; every other unsigned type reads its own name there. A line that names types limits what follows to them.

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn bit_width(self) -> u32
```

`impl u64`. Stable since 1.97.0; const since 1.97.0.

Returns the minimum number of bits required to represent `self`.

This method returns zero if `self` is zero.

## Examples

For `u64` and `usize`:

```rust
assert_eq!(0_u64.bit_width(), 0);
assert_eq!(0b111_u64.bit_width(), 3);
assert_eq!(0b1110_u64.bit_width(), 4);
assert_eq!(u64::MAX.bit_width(), 64);
```

Examples for [`u8`, `u16`, `u32` and `u128`](bit-width-examples.md).

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L590).
