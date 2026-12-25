# `Wrapping` integers: from the target's order to big or little endian with `to_be` and `to_le`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `to_be`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_be(self) -> Self
```

`impl Wrapping<i64>`. Nightly-only: `wrapping_int_impl`.

Converts `self` to big endian from the target's endianness.

On big endian this is a no-op. On little endian the bytes are
swapped.

### Examples

Basic usage:

For `i64`:

```rust
#![feature(wrapping_int_impl)]
use std::num::Wrapping;

let n = Wrapping(0x1Ai64);

if cfg!(target_endian = "big") {
    assert_eq!(n.to_be(), n)
} else {
    assert_eq!(n.to_be(), n.swap_bytes())
}
```

## `to_le`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_le(self) -> Self
```

`impl Wrapping<i64>`. Nightly-only: `wrapping_int_impl`.

Converts `self` to little endian from the target's endianness.

On little endian this is a no-op. On big endian the bytes are
swapped.

### Examples

Basic usage:

For `i64`:

```rust
#![feature(wrapping_int_impl)]
use std::num::Wrapping;

let n = Wrapping(0x1Ai64);

if cfg!(target_endian = "little") {
    assert_eq!(n.to_le(), n)
} else {
    assert_eq!(n.to_le(), n.swap_bytes())
}
```

Examples for other types: [`i8`, `i16` and `i32`](to-be-and-to-le-examples-i8-to-i32.md), [`i32`, `i128` and `isize`](to-be-and-to-le-examples-i32-to-isize.md), [`u8`, `u16` and `u32`](to-be-and-to-le-examples-u8-to-u32.md), [`u32`, `u64` and `u128`](to-be-and-to-le-examples-u32-to-u128.md), [`usize`](to-be-and-to-le-examples-usize.md).

Source: [`wrapping.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/wrapping.rs#L940).
