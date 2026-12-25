# `NonZero` integers: `swap_bytes`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn swap_bytes(self) -> Self
```

`impl NonZero<i64>`. Nightly-only: `nonzero_bitwise`.

Reverses the byte order of the integer.

## Examples

For `i64`, `isize`, `u64` and `usize`:

```rust
#![feature(nonzero_bitwise)]
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let n = NonZero::new(0x1234567890123456i64)?;
let m = n.swap_bytes();

assert_eq!(m, NonZero::new(0x5634129078563412)?);
# Some(())
# }
```

Examples for [`i8`, `i16`, `i32`, `i128`, `u8`, `u16`, `u32` and `u128`](swap-bytes-examples.md).

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2558).
