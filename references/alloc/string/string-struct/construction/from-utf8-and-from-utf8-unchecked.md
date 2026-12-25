# `String`: owned bytes as text with `from_utf8` and `from_utf8_unchecked`

## `from_utf8`

```rust
pub fn from_utf8(vec: Vec<u8>) -> Result<String, FromUtf8Error>
```

`impl String`. Stable since 1.0.0.

Converts a vector of bytes to a `String`.

A string ([`String`](../string-struct.md)) is made of bytes ([`u8`](../../../../core/primitive-types/integer-types/unsigned-types.md)), and a vector of bytes
([`Vec<u8>`](../../../vec/vec-struct/vec-struct.md)) is made of bytes, so this function converts between the
two. Not all byte slices are valid `String`s, however: `String`
requires that it is valid UTF-8. `from_utf8()` checks to ensure that
the bytes are valid UTF-8, and then does the conversion.

[Skipping the check with `from_utf8_unchecked`](../../../../core/str/from-utf8-function.md); [`from_utf8_unchecked`](#from_utf8_unchecked).

This method will take care to not copy the vector, for efficiency's
sake.

If you need a [`&str`](../../../../core/primitive-types/str-type/str-type.md) instead of a `String`, consider
[`str::from_utf8`](../../../../core/str/from-utf8-function.md).

The inverse of this method is [`into_bytes`](../conversions/as-bytes-and-into-bytes.md#into_bytes).

### Errors

Returns [`Err`](../../../../core/result/result-enum/result-enum.md) if the slice is not UTF-8 with a description as to why the
provided bytes are not UTF-8. The vector you moved in is also included.

### Examples

Basic usage:

```rust
// some bytes, in a vector
let sparkle_heart = vec![240, 159, 146, 150];

// We know these bytes are valid, so we'll use `unwrap()`.
let sparkle_heart = String::from_utf8(sparkle_heart).unwrap();

assert_eq!("💖", sparkle_heart);
```

Incorrect bytes:

```rust
// some invalid bytes, in a vector
let sparkle_heart = vec![0, 159, 146, 150];

assert!(String::from_utf8(sparkle_heart).is_err());
```

See the docs for [`FromUtf8Error`](../../from-utf8-error-struct/from-utf8-error-struct.md) for more details on what you can do
with this error.

## `from_utf8_unchecked`

```rust
#[must_use]
pub unsafe fn from_utf8_unchecked(bytes: Vec<u8>) -> String
```

`impl String`. Stable since 1.0.0.

Converts a vector of bytes to a `String` without checking that the
string contains valid UTF-8.

See the safe version, [`from_utf8`](#from_utf8), for more details.

### Safety

This function is unsafe because it does not check that the bytes passed
to it are valid UTF-8. If this constraint is violated, it may cause
memory unsafety issues with future users of the `String`, as the rest of
the standard library assumes that `String`s are valid UTF-8.

### Examples

```rust
// some bytes, in a vector
let sparkle_heart = vec![240, 159, 146, 150];

let sparkle_heart = unsafe {
    String::from_utf8_unchecked(sparkle_heart)
};

assert_eq!("💖", sparkle_heart);
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L569).
