# Integer types: `to_le_bytes`, signed types

Written out for `i64`; every other signed type reads its own name there. A line that names types limits what follows to them.

## `to_le_bytes`

For `i8`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_le_bytes(self) -> [u8; 1]
```

`impl i8`. Stable since 1.32.0; const since 1.44.0.

Returns the memory representation of this integer as a byte array in
little-endian byte order.

[Byte order has no meaning for `i8`](to-be-bytes-signed.md#to_be_bytes).

For `i16`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_le_bytes(self) -> [u8; 2]
```

`impl i16`. Stable since 1.32.0; const since 1.44.0.

Returns the memory representation of this integer as a byte array in
little-endian byte order.

For `i32`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_le_bytes(self) -> [u8; 4]
```

`impl i32`. Stable since 1.32.0; const since 1.44.0.

Returns the memory representation of this integer as a byte array in
little-endian byte order.

For `i64`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_le_bytes(self) -> [u8; 8]
```

`impl i64`. Stable since 1.32.0; const since 1.44.0.

Returns the memory representation of this integer as a byte array in
little-endian byte order.

For `i128`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_le_bytes(self) -> [u8; 16]
```

`impl i128`. Stable since 1.32.0; const since 1.44.0.

Returns the memory representation of this integer as a byte array in
little-endian byte order.

For `isize`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_le_bytes(self) -> [u8; 8]
```

`impl isize`. Stable since 1.32.0; const since 1.44.0.

Returns the memory representation of this integer as a byte array in
little-endian byte order.

**Note**: This function returns an array of length 2, 4 or 8 bytes
depending on the target pointer size.

### Examples

For `i64` and `isize`:

```rust
let bytes = 0x1234567890123456i64.to_le_bytes();
assert_eq!(bytes, [0x56, 0x34, 0x12, 0x90, 0x78, 0x56, 0x34, 0x12]);
```

Examples for [`i8`, `i16`, `i32` and `i128`](to-le-bytes-signed-examples.md).

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
