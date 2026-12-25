# Integer types: `from_ne_bytes`, on `u32`, `u64` and `u128`

Written out for `u64`; `u32` and `u128` read their own names there. A line that names types limits what follows to them.

## `from_ne_bytes`

For `u32`:

```rust
#[must_use]
pub const fn from_ne_bytes(bytes: [u8; 4]) -> Self
```

For `u64`:

```rust
#[must_use]
pub const fn from_ne_bytes(bytes: [u8; 8]) -> Self
```

For `u128`:

```rust
#[must_use]
pub const fn from_ne_bytes(bytes: [u8; 16]) -> Self
```

For all these types:

`impl u64`. Stable since 1.32.0; const since 1.44.0.

Creates a native endian integer value from its memory representation
as a byte array in native endianness.

As the target platform's native endianness is used, portable code
likely wants to use [`from_be_bytes`](from-be-bytes-u64-to-usize.md#from_be_bytes) or [`from_le_bytes`](from-le-bytes-u64-to-usize.md#from_le_bytes), as
appropriate instead.

### Examples

For `u32`:

```rust
let value = u32::from_ne_bytes(if cfg!(target_endian = "big") {
    [0x12, 0x34, 0x56, 0x78]
} else {
    [0x78, 0x56, 0x34, 0x12]
});
assert_eq!(value, 0x12345678);
```

For `u64`:

```rust
let value = u64::from_ne_bytes(if cfg!(target_endian = "big") {
    [0x12, 0x34, 0x56, 0x78, 0x90, 0x12, 0x34, 0x56]
} else {
    [0x56, 0x34, 0x12, 0x90, 0x78, 0x56, 0x34, 0x12]
});
assert_eq!(value, 0x1234567890123456);
```

For `u128`:

```rust
let value = u128::from_ne_bytes(if cfg!(target_endian = "big") {
    [0x12, 0x34, 0x56, 0x78, 0x90, 0x12, 0x34, 0x56, 0x78, 0x90, 0x12, 0x34, 0x56, 0x78, 0x90, 0x12]
} else {
    [0x12, 0x90, 0x78, 0x56, 0x34, 0x12, 0x90, 0x78, 0x56, 0x34, 0x12, 0x90, 0x78, 0x56, 0x34, 0x12]
});
assert_eq!(value, 0x12345678901234567890123456789012);
```

For all these types:

When starting from a slice rather than an array, fallible conversion APIs can be used:

```rust
fn read_ne_u64(input: &mut &[u8]) -> u64 {
    let (int_bytes, rest) = input.split_at(size_of::<u64>());
    *input = rest;
    u64::from_ne_bytes(int_bytes.try_into().unwrap())
}
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L1295).
