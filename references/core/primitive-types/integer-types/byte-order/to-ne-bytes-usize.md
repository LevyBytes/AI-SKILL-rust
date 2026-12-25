# Integer types: `to_ne_bytes`, on `usize`

## `to_ne_bytes`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_ne_bytes(self) -> [u8; 8]
```

`impl usize`. Stable since 1.32.0; const since 1.44.0.

Returns the memory representation of this integer as a byte array in
native byte order.

As the target platform's native endianness is used, portable code
should use [`to_be_bytes`](to-be-bytes-unsigned.md#to_be_bytes) or [`to_le_bytes`](to-le-bytes-unsigned.md#to_le_bytes), as appropriate,
instead.

**Note**: This function returns an array of length 2, 4 or 8 bytes
depending on the target pointer size.

### Examples

```rust
let bytes = 0x1234567890123456usize.to_ne_bytes();
assert_eq!(
    bytes,
    if cfg!(target_endian = "big") {
        [0x12, 0x34, 0x56, 0x78, 0x90, 0x12, 0x34, 0x56]
    } else {
        [0x56, 0x34, 0x12, 0x90, 0x78, 0x56, 0x34, 0x12]
    }
);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L1457).
