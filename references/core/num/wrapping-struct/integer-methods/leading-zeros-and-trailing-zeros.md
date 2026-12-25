# `Wrapping` integers: runs of zero bits with `leading_zeros` and `trailing_zeros`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `trailing_zeros`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn trailing_zeros(self) -> u32
```

`impl Wrapping<i64>`. Nightly-only: `wrapping_int_impl`.

Returns the number of trailing zeros in the binary representation of `self`.

### Examples

Basic usage:

```rust
#![feature(wrapping_int_impl)]
use std::num::Wrapping;

let n = Wrapping(0b0101000i64);

assert_eq!(n.trailing_zeros(), 3);
```

## `leading_zeros`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn leading_zeros(self) -> u32
```

`impl Wrapping<i64>`. Nightly-only: `wrapping_int_impl`.

Returns the number of leading zeros in the binary representation of `self`.

### Examples

Basic usage:

For the signed types:

```rust
#![feature(wrapping_int_impl)]
use std::num::Wrapping;

let n = Wrapping(i64::MAX) >> 2;

assert_eq!(n.leading_zeros(), 3);
```

For the unsigned types:

```rust
#![feature(wrapping_int_impl)]
use std::num::Wrapping;

let n = Wrapping(u64::MAX) >> 2;

assert_eq!(n.leading_zeros(), 2);
```

Source: [`wrapping.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/wrapping.rs#L940).
