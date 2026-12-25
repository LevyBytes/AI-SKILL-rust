# `NonZero` integers: from big or little endian to the target's order with `from_be` and `from_le`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `from_be`

```rust
#[must_use]
pub const fn from_be(x: Self) -> Self
```

`impl NonZero<i64>`. Nightly-only: `nonzero_bitwise`.

Converts an integer from big endian to the target's endianness.

On big endian this is a no-op. On little endian the bytes are
swapped.

### Examples

For `i64`:

```rust
#![feature(nonzero_bitwise)]
# use std::num::NonZero;
use std::num::NonZeroI64;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let n = NonZero::new(0x1Ai64)?;

if cfg!(target_endian = "big") {
    assert_eq!(NonZeroI64::from_be(n), n)
} else {
    assert_eq!(NonZeroI64::from_be(n), n.swap_bytes())
}
# Some(())
# }
```

## `from_le`

```rust
#[must_use]
pub const fn from_le(x: Self) -> Self
```

`impl NonZero<i64>`. Nightly-only: `nonzero_bitwise`.

Converts an integer from little endian to the target's endianness.

On little endian this is a no-op. On big endian the bytes are
swapped.

### Examples

For `i64`:

```rust
#![feature(nonzero_bitwise)]
# use std::num::NonZero;
use std::num::NonZeroI64;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let n = NonZero::new(0x1Ai64)?;

if cfg!(target_endian = "little") {
    assert_eq!(NonZeroI64::from_le(n), n)
} else {
    assert_eq!(NonZeroI64::from_le(n), n.swap_bytes())
}
# Some(())
# }
```

Examples for other types: [`i8` and `i16`](from-be-and-from-le-examples-i8-to-i16.md), [`i32` and `i128`](from-be-and-from-le-examples-i32-to-i128.md), [`isize`](from-be-and-from-le-examples-isize.md), [`u8` and `u16`](from-be-and-from-le-examples-u8-to-u16.md), [`u32` and `u64`](from-be-and-from-le-examples-u32-to-u64.md), [`u128` and `usize`](from-be-and-from-le-examples-u128-to-usize.md).

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2558).
