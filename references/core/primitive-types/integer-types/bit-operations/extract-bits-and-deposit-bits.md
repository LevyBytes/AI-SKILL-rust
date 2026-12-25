# Unsigned integer types: moving bits by mask with `extract_bits` and `deposit_bits`

Written out for `u64`; every other unsigned type reads its own name there. A line that names types limits what follows to them.

## `extract_bits`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn extract_bits(self, mask: Self) -> Self
```

`impl u64`. Nightly-only: `uint_gather_scatter_bits`.

Returns an integer with the bit locations specified by `mask` packed
contiguously into the least significant bits of the result.

```rust
#![feature(uint_gather_scatter_bits)]
let n: u64 = 0b1011_1100;

assert_eq!(n.extract_bits(0b0010_0100), 0b0000_0011);
assert_eq!(n.extract_bits(0xF0), 0b0000_1011);
```

## `deposit_bits`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn deposit_bits(self, mask: Self) -> Self
```

`impl u64`. Nightly-only: `uint_gather_scatter_bits`.

Returns an integer with the least significant bits of `self`
distributed to the bit locations specified by `mask`.

```rust
#![feature(uint_gather_scatter_bits)]
let n: u64 = 0b1010_1101;

assert_eq!(n.deposit_bits(0b0101_0101), 0b0101_0001);
assert_eq!(n.deposit_bits(0xF0), 0b1101_0000);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L590).
