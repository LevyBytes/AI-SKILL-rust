# `Saturating` integers: from big or little endian to the target's order with `from_be` and `from_le`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `from_be`

```rust
#[must_use]
pub const fn from_be(x: Self) -> Self
```

`impl Saturating<i64>`. Stable since 1.74.0; const since 1.74.0.

Converts an integer from big endian to the target's endianness.

On big endian this is a no-op. On little endian the bytes are
swapped.

### Examples

For `i64`:

```rust
use std::num::Saturating;

let n = Saturating(0x1Ai64);

if cfg!(target_endian = "big") {
    assert_eq!(<Saturating<i64>>::from_be(n), n)
} else {
    assert_eq!(<Saturating<i64>>::from_be(n), n.swap_bytes())
}
```

## `from_le`

```rust
#[must_use]
pub const fn from_le(x: Self) -> Self
```

`impl Saturating<i64>`. Stable since 1.74.0; const since 1.74.0.

Converts an integer from little endian to the target's endianness.

On little endian this is a no-op. On big endian the bytes are
swapped.

### Examples

For `i64`:

```rust
use std::num::Saturating;

let n = Saturating(0x1Ai64);

if cfg!(target_endian = "little") {
    assert_eq!(<Saturating<i64>>::from_le(n), n)
} else {
    assert_eq!(<Saturating<i64>>::from_le(n), n.swap_bytes())
}
```

Examples for other types: [`i8`, `i16` and `i32`](from-be-and-from-le-examples-i8-to-i32.md), [`i128` and `isize`](from-be-and-from-le-examples-i128-to-isize.md), [`u8`, `u16` and `u32`](from-be-and-from-le-examples-u8-to-u32.md), [`u64`, `u128` and `usize`](from-be-and-from-le-examples-u64-to-usize.md).

Source: [`saturating.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/saturating.rs#L891).
