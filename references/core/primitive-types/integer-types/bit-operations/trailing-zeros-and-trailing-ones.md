# Integer types: runs at the bottom with `trailing_zeros` and `trailing_ones`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `trailing_zeros`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn trailing_zeros(self) -> u32
```

`impl i64`. Stable since 1.0.0; const since 1.32.0.

For the signed types:

Returns the number of trailing zeros in the binary representation of `self`.

For the unsigned types:

Returns the number of trailing zeros in the binary representation
of `self`.

### Examples

For the signed types:

```rust
let n = -4i64;

assert_eq!(n.trailing_zeros(), 2);
```

## `trailing_ones`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn trailing_ones(self) -> u32
```

`impl i64`. Stable since 1.46.0; const since 1.46.0.

For the signed types:

Returns the number of trailing ones in the binary representation of `self`.

For the unsigned types:

Returns the number of trailing ones in the binary representation
of `self`.

### Examples

For the signed types:

```rust
let n = 3i64;

assert_eq!(n.trailing_ones(), 2);
```

Examples for other types: [`u8`, `u16` and `u32`](trailing-zeros-and-trailing-ones-examples-u8-to-u32.md), [`u64`, `u128` and `usize`](trailing-zeros-and-trailing-ones-examples-u64-to-usize.md).

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
