# Integer types: `from_le_bytes`, on `u8`, `u16` and `u32`

Written out for `u8`; `u16` and `u32` read their own names there. A line that names types limits what follows to them.

## `from_le_bytes`

For `u8`:

```rust
#[must_use]
pub const fn from_le_bytes(bytes: [u8; 1]) -> Self
```

`impl u8`. Stable since 1.32.0; const since 1.44.0.

Creates a native endian integer value from its representation
as a byte array in little endian.

[Byte order has no meaning for `u8`](to-be-bytes-unsigned.md#to_be_bytes).

For `u16`:

```rust
#[must_use]
pub const fn from_le_bytes(bytes: [u8; 2]) -> Self
```

`impl u16`. Stable since 1.32.0; const since 1.44.0.

Creates a native endian integer value from its representation
as a byte array in little endian.

For `u32`:

```rust
#[must_use]
pub const fn from_le_bytes(bytes: [u8; 4]) -> Self
```

`impl u32`. Stable since 1.32.0; const since 1.44.0.

Creates a native endian integer value from its representation
as a byte array in little endian.

### Examples

For `u8`:

```rust
let value = u8::from_le_bytes([0x12]);
assert_eq!(value, 0x12);
```

For `u16`:

```rust
let value = u16::from_le_bytes([0x34, 0x12]);
assert_eq!(value, 0x1234);
```

For `u32`:

```rust
let value = u32::from_le_bytes([0x78, 0x56, 0x34, 0x12]);
assert_eq!(value, 0x12345678);
```

For all these types:

When starting from a slice rather than an array, fallible conversion APIs can be used:

For `u8`:

```rust
fn read_le_u8(input: &mut &[u8]) -> u8 {
    let (int_bytes, rest) = input.split_at(size_of::<u8>());
    *input = rest;
    u8::from_le_bytes(int_bytes.try_into().unwrap())
}
```

For `u16` and `u32`:

```rust
fn read_le_u16(input: &mut &[u8]) -> u16 {
    let (int_bytes, rest) = input.split_at(size_of::<u16>());
    *input = rest;
    u16::from_le_bytes(int_bytes.try_into().unwrap())
}
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L590).
