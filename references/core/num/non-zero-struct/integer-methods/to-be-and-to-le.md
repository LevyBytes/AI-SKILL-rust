# `NonZero` integers: from the target's order to big or little endian with `to_be` and `to_le`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `to_be`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_be(self) -> Self
```

`impl NonZero<i64>`. Nightly-only: `nonzero_bitwise`.

Converts `self` to big endian from the target's endianness.

On big endian this is a no-op. On little endian the bytes are
swapped.

### Examples

For `i64`:

```rust
#![feature(nonzero_bitwise)]
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let n = NonZero::new(0x1Ai64)?;

if cfg!(target_endian = "big") {
    assert_eq!(n.to_be(), n)
} else {
    assert_eq!(n.to_be(), n.swap_bytes())
}
# Some(())
# }
```

## `to_le`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_le(self) -> Self
```

`impl NonZero<i64>`. Nightly-only: `nonzero_bitwise`.

Converts `self` to little endian from the target's endianness.

On little endian this is a no-op. On big endian the bytes are
swapped.

### Examples

For `i64`:

```rust
#![feature(nonzero_bitwise)]
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let n = NonZero::new(0x1Ai64)?;

if cfg!(target_endian = "little") {
    assert_eq!(n.to_le(), n)
} else {
    assert_eq!(n.to_le(), n.swap_bytes())
}
# Some(())
# }
```

Examples for other types: [`i8` and `i16`](to-be-and-to-le-examples-i8-to-i16.md), [`i32` and `i128`](to-be-and-to-le-examples-i32-to-i128.md), [`isize`](to-be-and-to-le-examples-isize.md), [`u8` and `u16`](to-be-and-to-le-examples-u8-to-u16.md), [`u32` and `u64`](to-be-and-to-le-examples-u32-to-u64.md), [`u128` and `usize`](to-be-and-to-le-examples-u128-to-usize.md).

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2558).
