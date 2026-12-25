# `Saturating` integers: from the target's order to big or little endian with `to_be` and `to_le`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `to_be`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_be(self) -> Self
```

`impl Saturating<i64>`. Stable since 1.74.0; const since 1.74.0.

Converts `self` to big endian from the target's endianness.

On big endian this is a no-op. On little endian the bytes are
swapped.

### Examples

For `i64`:

```rust
use std::num::Saturating;

let n = Saturating(0x1Ai64);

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

`impl Saturating<i64>`. Stable since 1.74.0; const since 1.74.0.

Converts `self` to little endian from the target's endianness.

On little endian this is a no-op. On big endian the bytes are
swapped.

### Examples

For `i64`:

```rust
use std::num::Saturating;

let n = Saturating(0x1Ai64);

if cfg!(target_endian = "little") {
    assert_eq!(n.to_le(), n)
} else {
    assert_eq!(n.to_le(), n.swap_bytes())
}
```

Examples for other types: [`i8`, `i16` and `i32`](to-be-and-to-le-examples-i8-to-i32.md), [`i128` and `isize`](to-be-and-to-le-examples-i128-to-isize.md), [`u8`, `u16` and `u32`](to-be-and-to-le-examples-u8-to-u32.md), [`u64`, `u128` and `usize`](to-be-and-to-le-examples-u64-to-usize.md).

Source: [`saturating.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/saturating.rs#L891).
