# Integer types: `from_le_bytes`, on `i8`, `i16` and `i32`

Written out for `i8`; `i16` and `i32` read their own names there. A line that names types limits what follows to them.

`u8` stands for the unsigned type of the same size.

## `from_le_bytes`

For `i8`:

```rust
#[must_use]
pub const fn from_le_bytes(bytes: [u8; 1]) -> Self
```

`impl i8`. Stable since 1.32.0; const since 1.44.0.

Creates an integer value from its representation as a byte array in
little endian.

[Byte order has no meaning for `i8`](to-be-bytes-signed.md#to_be_bytes).

For `i16`:

```rust
#[must_use]
pub const fn from_le_bytes(bytes: [u8; 2]) -> Self
```

`impl i16`. Stable since 1.32.0; const since 1.44.0.

Creates an integer value from its representation as a byte array in
little endian.

For `i32`:

```rust
#[must_use]
pub const fn from_le_bytes(bytes: [u8; 4]) -> Self
```

`impl i32`. Stable since 1.32.0; const since 1.44.0.

Creates an integer value from its representation as a byte array in
little endian.

### Examples

For `i8`:

```rust
let value = i8::from_le_bytes([0x12]);
assert_eq!(value, 0x12);
```

For `i16`:

```rust
let value = i16::from_le_bytes([0x34, 0x12]);
assert_eq!(value, 0x1234);
```

For `i32`:

```rust
let value = i32::from_le_bytes([0x78, 0x56, 0x34, 0x12]);
assert_eq!(value, 0x12345678);
```

For all these types:

When starting from a slice rather than an array, fallible conversion APIs can be used:

For `i8`:

```rust
fn read_le_i8(input: &mut &[u8]) -> i8 {
    let (int_bytes, rest) = input.split_at(size_of::<i8>());
    *input = rest;
    i8::from_le_bytes(int_bytes.try_into().unwrap())
}
```

For `i16` and `i32`:

```rust
fn read_le_i16(input: &mut &[u8]) -> i16 {
    let (int_bytes, rest) = input.split_at(size_of::<i16>());
    *input = rest;
    i16::from_le_bytes(int_bytes.try_into().unwrap())
}
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
