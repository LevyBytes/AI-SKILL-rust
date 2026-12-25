# `Wrapping` integers: from big or little endian to the target's order with `from_be` and `from_le`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `from_be`

```rust
#[must_use]
pub const fn from_be(x: Self) -> Self
```

`impl Wrapping<i64>`. Nightly-only: `wrapping_int_impl`.

Converts an integer from big endian to the target's endianness.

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
    assert_eq!(<Wrapping<i64>>::from_be(n), n)
} else {
    assert_eq!(<Wrapping<i64>>::from_be(n), n.swap_bytes())
}
```

## `from_le`

```rust
#[must_use]
pub const fn from_le(x: Self) -> Self
```

`impl Wrapping<i64>`. Nightly-only: `wrapping_int_impl`.

Converts an integer from little endian to the target's endianness.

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
    assert_eq!(<Wrapping<i64>>::from_le(n), n)
} else {
    assert_eq!(<Wrapping<i64>>::from_le(n), n.swap_bytes())
}
```

Examples for other types: [`i8`, `i16` and `i32`](from-be-and-from-le-examples-i8-to-i32.md), [`i32`, `i128` and `isize`](from-be-and-from-le-examples-i32-to-isize.md), [`u8`, `u16` and `u32`](from-be-and-from-le-examples-u8-to-u32.md), [`u32`, `u64` and `u128`](from-be-and-from-le-examples-u32-to-u128.md), [`usize`](from-be-and-from-le-examples-usize.md).

Source: [`wrapping.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/wrapping.rs#L940).
