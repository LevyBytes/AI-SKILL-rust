# `str`: `from_utf8`

```rust
pub const fn from_utf8(v: &[u8]) -> Result<&str, Utf8Error>
```

`impl str`. Stable since 1.87.0; const since 1.87.0.

Converts a slice of bytes to a string slice.

A string slice ([`&str`](../str-type.md)) is made of bytes ([`u8`](../../integer-types/unsigned-types.md)), and a byte slice
([`&[u8]`](../../slice-type/slice-type.md)) is made of bytes, so this function converts between
the two. Not all byte slices are valid string slices, however: [`&str`](../str-type.md) requires
that it is valid UTF-8. `from_utf8()` checks to ensure that the bytes are valid
UTF-8, and then does the conversion.

[Skipping the check with `from_utf8_unchecked`](../../../str/from-utf8-function.md).

If you need a `String` instead of a `&str`, consider
[`String::from_utf8`](../../../../alloc/string/string-struct/construction/from-utf8-and-from-utf8-unchecked.md#from_utf8).

Because you can stack-allocate a `[u8; N]`, and you can take a
[`&[u8]`](../../slice-type/slice-type.md) of it, this function is one way to have a
stack-allocated string. There is an example of this in the
examples section below.

## Errors

Returns `Err` if the slice is not UTF-8 with a description as to why the
provided slice is not UTF-8.

## Examples

Basic usage:

```rust
// some bytes, in a vector
let sparkle_heart = vec![240, 159, 146, 150];

// We can use the ? (try) operator to check if the bytes are valid
let sparkle_heart = str::from_utf8(&sparkle_heart)?;

assert_eq!("💖", sparkle_heart);
# Ok::<_, std::str::Utf8Error>(())
```

Incorrect bytes:

```rust
// some invalid bytes, in a vector
let sparkle_heart = vec![0, 159, 146, 150];

assert!(str::from_utf8(&sparkle_heart).is_err());
```

See the docs for [`Utf8Error`](../../../str/utf8-error-struct.md) for more details on the kinds of
errors that can be returned.

A "stack allocated string":

```rust
// some bytes, in a stack-allocated array
let sparkle_heart = [240, 159, 146, 150];

// We know these bytes are valid, so just use `unwrap()`.
let sparkle_heart: &str = str::from_utf8(&sparkle_heart).unwrap();

assert_eq!("💖", sparkle_heart);
```

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L253).
