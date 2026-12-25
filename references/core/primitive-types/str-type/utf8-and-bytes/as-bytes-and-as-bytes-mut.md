# `str`: `as_bytes` and `as_bytes_mut`

## `as_bytes`

```rust
#[must_use]
pub const fn as_bytes(&self) -> &[u8]
```

`impl str`. Stable since 1.0.0; const since 1.39.0.

Converts a string slice to a byte slice. To convert the byte slice back
into a string slice, use the [`from_utf8`](../../../str/from-utf8-function.md) function.

### Examples

```rust
let bytes = "bors".as_bytes();
assert_eq!(b"bors", bytes);
```

## `as_bytes_mut`

```rust
#[must_use]
pub const unsafe fn as_bytes_mut(&mut self) -> &mut [u8]
```

`impl str`. Stable since 1.20.0; const since 1.83.0.

Converts a mutable string slice to a mutable byte slice.

### Safety

The caller must ensure that the content of the slice is valid UTF-8
before the borrow ends and the underlying `str` is used.

Use of a `str` whose contents are not valid UTF-8 is undefined behavior.

### Examples

Basic usage:

```rust
let mut s = String::from("Hello");
let bytes = unsafe { s.as_bytes_mut() };

assert_eq!(b"Hello", bytes);
```

Mutability:

```rust
let mut s = String::from("🗻∈🌏");

unsafe {
    let bytes = s.as_bytes_mut();

    bytes[0] = 0xF0;
    bytes[1] = 0x9F;
    bytes[2] = 0x8D;
    bytes[3] = 0x94;
}

assert_eq!("🍔∈🌏", s);
```

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L513).
