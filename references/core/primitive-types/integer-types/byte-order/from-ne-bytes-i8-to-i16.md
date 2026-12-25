# Integer types: `from_ne_bytes`, on `i8` and `i16`

Written out for `i8`; `i16` reads its own name there. A line that names types limits what follows to them.

`u8` stands for the unsigned type of the same size.

## `from_ne_bytes`

For `i8`:

```rust
#[must_use]
pub const fn from_ne_bytes(bytes: [u8; 1]) -> Self
```

`impl i8`. Stable since 1.32.0; const since 1.44.0.

Creates an integer value from its memory representation as a byte
array in native endianness.

As the target platform's native endianness is used, portable code
likely wants to use [`from_be_bytes`](from-be-bytes-i8-to-i32.md#from_be_bytes) or [`from_le_bytes`](from-le-bytes-i8-to-i32.md#from_le_bytes), as
appropriate instead.

[Byte order has no meaning for `i8`](to-be-bytes-signed.md#to_be_bytes).

For `i16`:

```rust
#[must_use]
pub const fn from_ne_bytes(bytes: [u8; 2]) -> Self
```

`impl i16`. Stable since 1.32.0; const since 1.44.0.

Creates an integer value from its memory representation as a byte
array in native endianness.

As the target platform's native endianness is used, portable code
likely wants to use [`from_be_bytes`](from-be-bytes-i8-to-i32.md#from_be_bytes) or [`from_le_bytes`](from-le-bytes-i8-to-i32.md#from_le_bytes), as
appropriate instead.

### Examples

For `i8`:

```rust
let value = i8::from_ne_bytes(if cfg!(target_endian = "big") {
    [0x12]
} else {
    [0x12]
});
assert_eq!(value, 0x12);
```

For `i16`:

```rust
let value = i16::from_ne_bytes(if cfg!(target_endian = "big") {
    [0x12, 0x34]
} else {
    [0x34, 0x12]
});
assert_eq!(value, 0x1234);
```

For all these types:

When starting from a slice rather than an array, fallible conversion APIs can be used:

For `i8`:

```rust
fn read_ne_i8(input: &mut &[u8]) -> i8 {
    let (int_bytes, rest) = input.split_at(size_of::<i8>());
    *input = rest;
    i8::from_ne_bytes(int_bytes.try_into().unwrap())
}
```

For `i16`:

```rust
fn read_ne_i16(input: &mut &[u8]) -> i16 {
    let (int_bytes, rest) = input.split_at(size_of::<i16>());
    *input = rest;
    i16::from_ne_bytes(int_bytes.try_into().unwrap())
}
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
