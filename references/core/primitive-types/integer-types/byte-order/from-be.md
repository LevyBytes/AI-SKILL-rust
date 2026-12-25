# Integer types: `from_be`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `from_be`

For the signed types:

```rust
#[must_use]
pub const fn from_be(x: Self) -> Self
```

`impl i64`. Stable since 1.0.0; const since 1.32.0.

Converts an integer from big endian to the target's endianness.

On big endian this is a no-op. On little endian the bytes are swapped.

See also [from_be_bytes()](from-be-bytes-i64-to-isize.md#from_be_bytes).

For the unsigned types:

```rust
#[must_use]
pub const fn from_be(x: Self) -> Self
```

`impl u64`. Stable since 1.0.0; const since 1.32.0.

Converts an integer from big endian to the target's endianness.

On big endian this is a no-op. On little endian the bytes are
swapped.

### Examples

For `i64`:

```rust
let n = 0x1Ai64;

if cfg!(target_endian = "big") {
    assert_eq!(i64::from_be(n), n)
} else {
    assert_eq!(i64::from_be(n), n.swap_bytes())
}
```

Examples for other types: [`i8`, `i16`, `i32`, `i128` and `isize`](from-be-examples-i8-to-isize.md), [`u8`, `u16`, `u32`, `u64`, `u128` and `usize`](from-be-examples-u8-to-usize.md).

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
