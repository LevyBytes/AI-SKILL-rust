# Integer types: runs at the top with `leading_zeros` and `leading_ones`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `leading_zeros`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn leading_zeros(self) -> u32
```

`impl i64`. Stable since 1.0.0; const since 1.32.0.

Returns the number of leading zeros in the binary representation of `self`.

Depending on what you're doing with the value, you might also be interested in the
[`ilog2`](../powers-roots-and-logarithms/ilog2-and-checked-ilog2.md#ilog2) function which returns a consistent number, even if the type widens.

### Examples

For the signed types:

```rust
let n = -1i64;

assert_eq!(n.leading_zeros(), 0);
```

## `leading_ones`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn leading_ones(self) -> u32
```

`impl i64`. Stable since 1.46.0; const since 1.46.0.

Returns the number of leading ones in the binary representation of `self`.

### Examples

For `i64` and `isize`:

```rust
let n = -1i64;

assert_eq!(n.leading_ones(), 64);
```

Examples for other types: [`i8`, `i16`, `i32` and `i128`](leading-zeros-and-leading-ones-examples-i8-to-i128.md), [`u8`, `u16` and `u32`](leading-zeros-and-leading-ones-examples-u8-to-u32.md), [`u64`, `u128` and `usize`](leading-zeros-and-leading-ones-examples-u64-to-usize.md).

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
