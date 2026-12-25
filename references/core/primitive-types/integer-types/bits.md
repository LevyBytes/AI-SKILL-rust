# Integer types: the width `BITS`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `BITS`

For the signed types:

```rust
pub const BITS: u32 = u64::BITS
```

For the unsigned types:

```rust
pub const BITS: u32
```

For all these types:

`impl i64`. Stable since 1.53.0.

The size of this integer type in bits.

### Examples

Examples for [`i8`, `i16`, `i32`, `i64`, `i128`, `isize`, `u8`, `u16`, `u32`, `u64`, `u128` and `usize`](bits-examples.md).

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1397), [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs), [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L483).
