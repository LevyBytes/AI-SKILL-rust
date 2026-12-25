# Integer types: `to_ne_bytes`, on `i8` and `i16`

Written out for `i8`; `i16` reads its own name there. A line that names types limits what follows to them.

`u8` stands for the unsigned type of the same size.

## `to_ne_bytes`

For `i8`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_ne_bytes(self) -> [u8; 1]
```

`impl i8`. Stable since 1.32.0; const since 1.44.0.

Returns the memory representation of this integer as a byte array in
native byte order.

As the target platform's native endianness is used, portable code
should use [`to_be_bytes`](to-be-bytes-signed.md#to_be_bytes) or [`to_le_bytes`](to-le-bytes-signed.md#to_le_bytes), as appropriate,
instead.

[Byte order has no meaning for `i8`](to-be-bytes-signed.md#to_be_bytes).

For `i16`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_ne_bytes(self) -> [u8; 2]
```

`impl i16`. Stable since 1.32.0; const since 1.44.0.

Returns the memory representation of this integer as a byte array in
native byte order.

As the target platform's native endianness is used, portable code
should use [`to_be_bytes`](to-be-bytes-signed.md#to_be_bytes) or [`to_le_bytes`](to-le-bytes-signed.md#to_le_bytes), as appropriate,
instead.

### Examples

For `i8`:

```rust
let bytes = 0x12i8.to_ne_bytes();
assert_eq!(
    bytes,
    if cfg!(target_endian = "big") {
        [0x12]
    } else {
        [0x12]
    }
);
```

For `i16`:

```rust
let bytes = 0x1234i16.to_ne_bytes();
assert_eq!(
    bytes,
    if cfg!(target_endian = "big") {
        [0x12, 0x34]
    } else {
        [0x34, 0x12]
    }
);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
