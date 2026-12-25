# Float types: `from_ne_bytes`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## `from_ne_bytes`

For `f16`:

```rust
#[must_use]
pub const fn from_ne_bytes(bytes: [u8; 2]) -> Self
```

For `f32`:

```rust
#[must_use]
pub const fn from_ne_bytes(bytes: [u8; 4]) -> Self
```

For `f64`:

```rust
#[must_use]
pub const fn from_ne_bytes(bytes: [u8; 8]) -> Self
```

For `f128`:

```rust
#[must_use]
pub const fn from_ne_bytes(bytes: [u8; 16]) -> Self
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.40.0; const since 1.83.0.

For all these types:

Creates a floating point value from its representation as a byte array in native endian.

As the target platform's native endianness is used, portable code
likely wants to use [`from_be_bytes`](from-be-bytes.md#from_be_bytes) or [`from_le_bytes`](from-le-bytes.md#from_le_bytes), as
appropriate instead.

See [`from_bits`](from-bits-f64-to-f128.md#from_bits) for some discussion of the
portability of this operation (there are almost no issues).

### Examples

For `f64`:

```rust
let value = f64::from_ne_bytes(if cfg!(target_endian = "big") {
    [0x40, 0x29, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00]
} else {
    [0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x29, 0x40]
});
assert_eq!(value, 12.5);
```

Examples for [`f16`, `f32` and `f128`](from-ne-bytes-examples.md).

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L1297), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L1484), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L1462), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L1308).
