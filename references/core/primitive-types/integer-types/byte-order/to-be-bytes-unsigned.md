# Integer types: `to_be_bytes`, unsigned types

Written out for `u64`; every other unsigned type reads its own name there. A line that names types limits what follows to them.

## `to_be_bytes`

For `u8`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_be_bytes(self) -> [u8; 1]
```

`impl u8`. Stable since 1.32.0; const since 1.44.0.

Returns the memory representation of this integer as a byte array in
big-endian (network) byte order.

**Note**: This function is meaningless on `u8`. Byte order does not exist as a
concept for byte-sized integers. This function is only provided in symmetry
with larger integer types.

For `u16`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_be_bytes(self) -> [u8; 2]
```

`impl u16`. Stable since 1.32.0; const since 1.44.0.

Returns the memory representation of this integer as a byte array in
big-endian (network) byte order.

For `u32`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_be_bytes(self) -> [u8; 4]
```

`impl u32`. Stable since 1.32.0; const since 1.44.0.

Returns the memory representation of this integer as a byte array in
big-endian (network) byte order.

For `u64`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_be_bytes(self) -> [u8; 8]
```

`impl u64`. Stable since 1.32.0; const since 1.44.0.

Returns the memory representation of this integer as a byte array in
big-endian (network) byte order.

For `u128`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_be_bytes(self) -> [u8; 16]
```

`impl u128`. Stable since 1.32.0; const since 1.44.0.

Returns the memory representation of this integer as a byte array in
big-endian (network) byte order.

For `usize`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_be_bytes(self) -> [u8; 8]
```

`impl usize`. Stable since 1.32.0; const since 1.44.0.

Returns the memory representation of this integer as a byte array in
big-endian (network) byte order.

**Note**: This function returns an array of length 2, 4 or 8 bytes
depending on the target pointer size.

### Examples

For `u64` and `usize`:

```rust
let bytes = 0x1234567890123456u64.to_be_bytes();
assert_eq!(bytes, [0x12, 0x34, 0x56, 0x78, 0x90, 0x12, 0x34, 0x56]);
```

Examples for [`u8`, `u16`, `u32` and `u128`](to-be-bytes-unsigned-examples.md).

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L590).
