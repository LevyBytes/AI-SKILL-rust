# Integer types: `to_le`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `to_le`

For the signed types:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_le(self) -> Self
```

`impl i64`. Stable since 1.0.0; const since 1.32.0.

Swaps bytes of `self` on big endian targets.

On little endian this is a no-op.

The returned value has the same type as `self`, and will be interpreted
as (a potentially different) value of a native-endian
`i64`.

See [`to_le_bytes()`](to-le-bytes-signed.md#to_le_bytes) for a type-safe alternative.

For the unsigned types:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_le(self) -> Self
```

`impl u64`. Stable since 1.0.0; const since 1.32.0.

Converts `self` to little endian from the target's endianness.

On little endian this is a no-op. On big endian the bytes are
swapped.

### Examples

For `i64`:

```rust
let n = 0x1Ai64;

if cfg!(target_endian = "little") {
    assert_eq!(n.to_le(), n)
} else {
    assert_eq!(n.to_le(), n.swap_bytes())
}
```

Examples for other types: [`i8`, `i16`, `i32`, `i128` and `isize`](to-le-examples-i8-to-isize.md), [`u8`, `u16`, `u32`, `u64`, `u128` and `usize`](to-le-examples-u8-to-usize.md).

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
