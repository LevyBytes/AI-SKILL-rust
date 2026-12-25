# `Wrapping` integers: rotation with `rotate_left` and `rotate_right`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `rotate_left`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn rotate_left(self, n: u32) -> Self
```

`impl Wrapping<i64>`. Nightly-only: `wrapping_int_impl`.

Shifts the bits to the left by a specified amount, `n`,
wrapping the truncated bits to the end of the resulting
integer.

Please note this isn't the same operation as the `<<` shifting
operator!

### Examples

Basic usage:

For `i64`:

```rust
#![feature(wrapping_int_impl)]
use std::num::Wrapping;

let n: Wrapping<i64> = Wrapping(0x0123456789ABCDEF);
let m: Wrapping<i64> = Wrapping(-0x76543210FEDCBA99);

assert_eq!(n.rotate_left(32), m);
```

## `rotate_right`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn rotate_right(self, n: u32) -> Self
```

`impl Wrapping<i64>`. Nightly-only: `wrapping_int_impl`.

Shifts the bits to the right by a specified amount, `n`,
wrapping the truncated bits to the beginning of the resulting
integer.

Please note this isn't the same operation as the `>>` shifting
operator!

### Examples

Basic usage:

For `i64`:

```rust
#![feature(wrapping_int_impl)]
use std::num::Wrapping;

let n: Wrapping<i64> = Wrapping(0x0123456789ABCDEF);
let m: Wrapping<i64> = Wrapping(-0xFEDCBA987654322);

assert_eq!(n.rotate_right(4), m);
```

Examples for [`i8`, `i16`, `i32`, `i128`, `isize`, `u8`, `u16`, `u32`, `u64`, `u128` and `usize`](rotate-left-and-rotate-right-examples.md).

Source: [`wrapping.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/wrapping.rs#L940).
