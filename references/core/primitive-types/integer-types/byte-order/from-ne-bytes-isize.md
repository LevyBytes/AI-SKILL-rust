# Integer types: `from_ne_bytes`, on `isize`

## `from_ne_bytes`

```rust
#[must_use]
pub const fn from_ne_bytes(bytes: [u8; 8]) -> Self
```

`impl isize`. Stable since 1.32.0; const since 1.44.0.

Creates an integer value from its memory representation as a byte
array in native endianness.

As the target platform's native endianness is used, portable code
likely wants to use [`from_be_bytes`](from-be-bytes-i64-to-isize.md#from_be_bytes) or [`from_le_bytes`](from-le-bytes-i64-to-isize.md#from_le_bytes), as
appropriate instead.

**Note**: This function takes an array of length 2, 4 or 8 bytes
depending on the target pointer size.

### Examples

```rust
let value = isize::from_ne_bytes(if cfg!(target_endian = "big") {
    [0x12, 0x34, 0x56, 0x78, 0x90, 0x12, 0x34, 0x56]
} else {
    [0x56, 0x34, 0x12, 0x90, 0x78, 0x56, 0x34, 0x12]
});
assert_eq!(value, 0x1234567890123456);
```

When starting from a slice rather than an array, fallible conversion APIs can be used:

```rust
fn read_ne_isize(input: &mut &[u8]) -> isize {
    let (int_bytes, rest) = input.split_at(size_of::<isize>());
    *input = rest;
    isize::from_ne_bytes(int_bytes.try_into().unwrap())
}
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L563).
