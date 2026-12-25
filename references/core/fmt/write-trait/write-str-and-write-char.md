# `Write`: `write_str` and `write_char`

## `write_str`

```rust
fn write_str(&mut self, s: &str) -> Result
```

Required. Stable since 1.0.0.

Writes a string slice into this writer, returning whether the write
succeeded.

This method can only succeed if the entire string slice was successfully
written, and this method will not return until all data has been
written or an error occurs.

### Errors

This function will return an instance of [`std::fmt::Error`](../error-struct.md) on error.

The purpose of that error is to abort the formatting operation when the underlying
destination encounters some error preventing it from accepting more text;
in particular, it does not communicate any information about *what* error occurred.
It should generally be propagated rather than handled, at least when implementing
formatting traits.

### Examples

```rust
use std::fmt::{Error, Write};

fn writer<W: Write>(f: &mut W, s: &str) -> Result<(), Error> {
    f.write_str(s)
}

let mut buf = String::new();
writer(&mut buf, "hola")?;
assert_eq!(&buf, "hola");
# std::fmt::Result::Ok(())
```

## `write_char`

```rust
fn write_char(&mut self, c: char) -> Result
```

Provided. Stable since 1.1.0.

Writes a [`char`](../../primitive-types/char-type/char-type.md) into this writer, returning whether the write succeeded.

A single [`char`](../../primitive-types/char-type/char-type.md) may be encoded as more than one byte.
This method can only succeed if the entire byte sequence was successfully
written, and this method will not return until all data has been
written or an error occurs.

### Errors

This function will return an instance of [`Error`](../error-struct.md) on error.

### Examples

```rust
use std::fmt::{Error, Write};

fn writer<W: Write>(f: &mut W, c: char) -> Result<(), Error> {
    f.write_char(c)
}

let mut buf = String::new();
writer(&mut buf, 'a')?;
writer(&mut buf, 'b')?;
assert_eq!(&buf, "ab");
# std::fmt::Result::Ok(())
```

Source: [`fmt`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/mod.rs#L156).
