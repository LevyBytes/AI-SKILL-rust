# Integer types: `from_le_bytes`, on `i64`, `i128` and `isize`

Written out for `i64`; `i128` and `isize` read their own names there. A line that names types limits what follows to them.

## `from_le_bytes`

For `i64`:

```rust
#[must_use]
pub const fn from_le_bytes(bytes: [u8; 8]) -> Self
```

`impl i64`. Stable since 1.32.0; const since 1.44.0.

Creates an integer value from its representation as a byte array in
little endian.

For `i128`:

```rust
#[must_use]
pub const fn from_le_bytes(bytes: [u8; 16]) -> Self
```

`impl i128`. Stable since 1.32.0; const since 1.44.0.

Creates an integer value from its representation as a byte array in
little endian.

For `isize`:

```rust
#[must_use]
pub const fn from_le_bytes(bytes: [u8; 8]) -> Self
```

`impl isize`. Stable since 1.32.0; const since 1.44.0.

Creates an integer value from its representation as a byte array in
little endian.

**Note**: This function takes an array of length 2, 4 or 8 bytes
depending on the target pointer size.

### Examples

For `i64` and `isize`:

```rust
let value = i64::from_le_bytes([0x56, 0x34, 0x12, 0x90, 0x78, 0x56, 0x34, 0x12]);
assert_eq!(value, 0x1234567890123456);
```

For `i128`:

```rust
let value = i128::from_le_bytes([0x12, 0x90, 0x78, 0x56, 0x34, 0x12, 0x90, 0x78, 0x56, 0x34, 0x12, 0x90, 0x78, 0x56, 0x34, 0x12]);
assert_eq!(value, 0x12345678901234567890123456789012);
```

For all these types:

When starting from a slice rather than an array, fallible conversion APIs can be used:

```rust
fn read_le_i64(input: &mut &[u8]) -> i64 {
    let (int_bytes, rest) = input.split_at(size_of::<i64>());
    *input = rest;
    i64::from_le_bytes(int_bytes.try_into().unwrap())
}
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L458).
