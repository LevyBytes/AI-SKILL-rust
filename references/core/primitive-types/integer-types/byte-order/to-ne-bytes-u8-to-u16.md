# Integer types: `to_ne_bytes`, on `u8` and `u16`

Written out for `u8`; `u16` reads its own name there. A line that names types limits what follows to them.

## `to_ne_bytes`

For `u8`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_ne_bytes(self) -> [u8; 1]
```

`impl u8`. Stable since 1.32.0; const since 1.44.0.

Returns the memory representation of this integer as a byte array in
native byte order.

As the target platform's native endianness is used, portable code
should use [`to_be_bytes`](to-be-bytes-unsigned.md#to_be_bytes) or [`to_le_bytes`](to-le-bytes-unsigned.md#to_le_bytes), as appropriate,
instead.

[Byte order has no meaning for `u8`](to-be-bytes-unsigned.md#to_be_bytes).

For `u16`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_ne_bytes(self) -> [u8; 2]
```

`impl u16`. Stable since 1.32.0; const since 1.44.0.

Returns the memory representation of this integer as a byte array in
native byte order.

As the target platform's native endianness is used, portable code
should use [`to_be_bytes`](to-be-bytes-unsigned.md#to_be_bytes) or [`to_le_bytes`](to-le-bytes-unsigned.md#to_le_bytes), as appropriate,
instead.

### Examples

For `u8`:

```rust
let bytes = 0x12u8.to_ne_bytes();
assert_eq!(
    bytes,
    if cfg!(target_endian = "big") {
        [0x12]
    } else {
        [0x12]
    }
);
```

For `u16`:

```rust
let bytes = 0x1234u16.to_ne_bytes();
assert_eq!(
    bytes,
    if cfg!(target_endian = "big") {
        [0x12, 0x34]
    } else {
        [0x34, 0x12]
    }
);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L590).
