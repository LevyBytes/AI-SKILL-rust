# Integer types: `count_ones`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `count_ones`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn count_ones(self) -> u32
```

`impl i64`. Stable since 1.0.0; const since 1.32.0.

Returns the number of ones in the binary representation of `self`.

### Examples

For the signed types:

```rust
let n = 0b100_0000i64;

assert_eq!(n.count_ones(), 1);
```

Examples for [`u8`, `u16`, `u32`, `u64`, `u128` and `usize`](count-ones-examples.md).

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
