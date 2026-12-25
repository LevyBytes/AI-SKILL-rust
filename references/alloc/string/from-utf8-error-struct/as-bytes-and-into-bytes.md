# `FromUtf8Error`: getting the bytes back with `as_bytes` and `into_bytes`

## `as_bytes`

```rust
#[must_use]
pub fn as_bytes(&self) -> &[u8]
```

`impl FromUtf8Error`. Stable since 1.26.0.

Returns a slice of [`u8`](../../../core/primitive-types/integer-types/unsigned-types.md)s bytes that were attempted to convert to a `String`.

### Examples

```rust
// some invalid bytes, in a vector
let bytes = vec![0, 159];

let value = String::from_utf8(bytes);

assert_eq!(&[0, 159], value.unwrap_err().as_bytes());
```

## `into_bytes`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub fn into_bytes(self) -> Vec<u8>
```

`impl FromUtf8Error`. Stable since 1.0.0.

Returns the bytes that were attempted to convert to a `String`.

This method is carefully constructed to avoid allocation. It will
consume the error, moving out the bytes, so that a copy of the bytes
does not need to be made.

### Examples

```rust
// some invalid bytes, in a vector
let bytes = vec![0, 159];

let value = String::from_utf8(bytes);

assert_eq!(vec![0, 159], value.unwrap_err().into_bytes());
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L2283).
