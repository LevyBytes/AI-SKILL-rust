# `core::simd::ToBytes` trait: vectors as bytes

```rust
pub trait ToBytes
```

`std::simd::ToBytes`, also `core::simd::ToBytes`. Nightly-only: `portable_simd`.

Converts SIMD vectors to vectors of bytes

## `Bytes`

```rust
type Bytes: Copy + Unpin + Send + Sync + AsRef<[u8]> + AsMut<[u8]> + SimdUint<Scalar = u8> + 'static
```

Required. Nightly-only: `portable_simd`.

This type, reinterpreted as bytes.

## `to_ne_bytes`

```rust
fn to_ne_bytes(self) -> Self::Bytes
```

Required. Nightly-only: `portable_simd`.

Returns the memory representation of this integer as a byte array in native byte
order.

## `to_be_bytes`

```rust
fn to_be_bytes(self) -> Self::Bytes
```

Required. Nightly-only: `portable_simd`.

Returns the memory representation of this integer as a byte array in big-endian
(network) byte order.

## `to_le_bytes`

```rust
fn to_le_bytes(self) -> Self::Bytes
```

Required. Nightly-only: `portable_simd`.

Returns the memory representation of this integer as a byte array in little-endian
byte order.

## `from_ne_bytes`

```rust
fn from_ne_bytes(bytes: Self::Bytes) -> Self
```

Required. Nightly-only: `portable_simd`.

Creates a native endian integer value from its memory representation as a byte array
in native endianness.

## `from_be_bytes`

```rust
fn from_be_bytes(bytes: Self::Bytes) -> Self
```

Required. Nightly-only: `portable_simd`.

Creates an integer value from its representation as a byte array in big endian.

## `from_le_bytes`

```rust
fn from_le_bytes(bytes: Self::Bytes) -> Self
```

Required. Nightly-only: `portable_simd`.

Creates an integer value from its representation as a byte array in little endian.

Source: [`to_bytes.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/to_bytes.rs#L7).
