# Integer types: `from_le_bytes`, on `u64`, `u128` and `usize`

Written out for `u64`; `u128` and `usize` read their own names there. A line that names types limits what follows to them.

## `from_le_bytes`

For `u64`:

```rust
#[must_use]
pub const fn from_le_bytes(bytes: [u8; 8]) -> Self
```

`impl u64`. Stable since 1.32.0; const since 1.44.0.

Creates a native endian integer value from its representation
as a byte array in little endian.

For `u128`:

```rust
#[must_use]
pub const fn from_le_bytes(bytes: [u8; 16]) -> Self
```

`impl u128`. Stable since 1.32.0; const since 1.44.0.

Creates a native endian integer value from its representation
as a byte array in little endian.

For `usize`:

```rust
#[must_use]
pub const fn from_le_bytes(bytes: [u8; 8]) -> Self
```

`impl usize`. Stable since 1.32.0; const since 1.44.0.

Creates a native endian integer value from its representation
as a byte array in little endian.

**Note**: This function takes an array of length 2, 4 or 8 bytes
depending on the target pointer size.

### Examples

For `u64` and `usize`:

```rust
let value = u64::from_le_bytes([0x56, 0x34, 0x12, 0x90, 0x78, 0x56, 0x34, 0x12]);
assert_eq!(value, 0x1234567890123456);
```

For `u128`:

```rust
let value = u128::from_le_bytes([0x12, 0x90, 0x78, 0x56, 0x34, 0x12, 0x90, 0x78, 0x56, 0x34, 0x12, 0x90, 0x78, 0x56, 0x34, 0x12]);
assert_eq!(value, 0x12345678901234567890123456789012);
```

For all these types:

When starting from a slice rather than an array, fallible conversion APIs can be used:

```rust
fn read_le_u64(input: &mut &[u8]) -> u64 {
    let (int_bytes, rest) = input.split_at(size_of::<u64>());
    *input = rest;
    u64::from_le_bytes(int_bytes.try_into().unwrap())
}
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L1327).
