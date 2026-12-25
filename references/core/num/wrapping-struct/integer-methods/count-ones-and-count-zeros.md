# `Wrapping` integers: counting bits with `count_ones` and `count_zeros`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `count_ones`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn count_ones(self) -> u32
```

`impl Wrapping<i64>`. Nightly-only: `wrapping_int_impl`.

Returns the number of ones in the binary representation of `self`.

### Examples

Basic usage:

```rust
#![feature(wrapping_int_impl)]
use std::num::Wrapping;

let n = Wrapping(0b01001100i64);

assert_eq!(n.count_ones(), 3);
```

## `count_zeros`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn count_zeros(self) -> u32
```

`impl Wrapping<i64>`. Nightly-only: `wrapping_int_impl`.

Returns the number of zeros in the binary representation of `self`.

### Examples

Basic usage:

```rust
#![feature(wrapping_int_impl)]
use std::num::Wrapping;

assert_eq!(Wrapping(!0i64).count_zeros(), 0);
```

Source: [`wrapping.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/wrapping.rs#L940).
