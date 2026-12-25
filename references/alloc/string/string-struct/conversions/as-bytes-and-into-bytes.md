# `String`: its UTF-8 bytes with `as_bytes` and `into_bytes`

## `into_bytes`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub const fn into_bytes(self) -> Vec<u8>
```

`impl String`. Stable since 1.0.0; const since 1.87.0.

Converts a `String` into a byte vector.

This consumes the `String`, so we do not need to copy its contents.

### Examples

```rust
let s = String::from("hello");
let bytes = s.into_bytes();

assert_eq!(&[104, 101, 108, 108, 111][..], &bytes[..]);
```

## `as_bytes`

```rust
#[must_use]
pub const fn as_bytes(&self) -> &[u8]
```

`impl String`. Stable since 1.0.0; const since 1.87.0.

Returns a byte slice of this `String`'s contents.

The inverse of this method is [`from_utf8`](../construction/from-utf8-and-from-utf8-unchecked.md#from_utf8).

### Examples

```rust
let s = String::from("hello");

assert_eq!(&[104, 101, 108, 108, 111], s.as_bytes());
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L1059).
