# Integer types: `from_ne_bytes`, on `u8` and `u16`

Written out for `u8`; `u16` reads its own name there. A line that names types limits what follows to them.

## `from_ne_bytes`

For `u8`:

```rust
#[must_use]
pub const fn from_ne_bytes(bytes: [u8; 1]) -> Self
```

`impl u8`. Stable since 1.32.0; const since 1.44.0.

Creates a native endian integer value from its memory representation
as a byte array in native endianness.

As the target platform's native endianness is used, portable code
likely wants to use [`from_be_bytes`](from-be-bytes-u8-to-u32.md#from_be_bytes) or [`from_le_bytes`](from-le-bytes-u8-to-u32.md#from_le_bytes), as
appropriate instead.

[Byte order has no meaning for `u8`](to-be-bytes-unsigned.md#to_be_bytes).

For `u16`:

```rust
#[must_use]
pub const fn from_ne_bytes(bytes: [u8; 2]) -> Self
```

`impl u16`. Stable since 1.32.0; const since 1.44.0.

Creates a native endian integer value from its memory representation
as a byte array in native endianness.

As the target platform's native endianness is used, portable code
likely wants to use [`from_be_bytes`](from-be-bytes-u8-to-u32.md#from_be_bytes) or [`from_le_bytes`](from-le-bytes-u8-to-u32.md#from_le_bytes), as
appropriate instead.

### Examples

For `u8`:

```rust
let value = u8::from_ne_bytes(if cfg!(target_endian = "big") {
    [0x12]
} else {
    [0x12]
});
assert_eq!(value, 0x12);
```

For `u16`:

```rust
let value = u16::from_ne_bytes(if cfg!(target_endian = "big") {
    [0x12, 0x34]
} else {
    [0x34, 0x12]
});
assert_eq!(value, 0x1234);
```

For all these types:

When starting from a slice rather than an array, fallible conversion APIs can be used:

For `u8`:

```rust
fn read_ne_u8(input: &mut &[u8]) -> u8 {
    let (int_bytes, rest) = input.split_at(size_of::<u8>());
    *input = rest;
    u8::from_ne_bytes(int_bytes.try_into().unwrap())
}
```

For `u16`:

```rust
fn read_ne_u16(input: &mut &[u8]) -> u16 {
    let (int_bytes, rest) = input.split_at(size_of::<u16>());
    *input = rest;
    u16::from_ne_bytes(int_bytes.try_into().unwrap())
}
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L590).
