# `NonZero` integers: rotation with `rotate_left` and `rotate_right`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `rotate_left`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn rotate_left(self, n: u32) -> Self
```

`impl NonZero<i64>`. Nightly-only: `nonzero_bitwise`.

Shifts the bits to the left by a specified amount, `n`,
wrapping the truncated bits to the end of the resulting integer.

Please note this isn't the same operation as the `<<` shifting operator!

### Examples

For `i64`, `isize`, `u64` and `usize`:

```rust
#![feature(nonzero_bitwise)]
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let n = NonZero::new(0xaa00000000006e1i64)?;
let m = NonZero::new(0x6e10aa)?;

assert_eq!(n.rotate_left(12), m);
# Some(())
# }
```

## `rotate_right`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn rotate_right(self, n: u32) -> Self
```

`impl NonZero<i64>`. Nightly-only: `nonzero_bitwise`.

Shifts the bits to the right by a specified amount, `n`,
wrapping the truncated bits to the beginning of the resulting
integer.

Please note this isn't the same operation as the `>>` shifting operator!

### Examples

For `i64`:

```rust
#![feature(nonzero_bitwise)]
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let n = NonZero::new(0x6e10aai64)?;
let m = NonZero::new(0xaa00000000006e1)?;

assert_eq!(n.rotate_right(12), m);
# Some(())
# }
```

Examples for other types: [`i8`, `i16`, `i32` and `u32`](rotate-left-and-rotate-right-examples-i8-to-u32.md), [`i32`, `i128`, `isize`, `u32` and `u128`](rotate-left-and-rotate-right-examples-i32-to-u128.md), [`u8`, `u16` and `u64`](rotate-left-and-rotate-right-examples-u8-to-u64.md), [`usize`](rotate-left-and-rotate-right-examples-usize.md).

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2558).
