# `Write`: `write_fmt`

```rust
fn write_fmt(&mut self, args: Arguments<'_>) -> Result
```

Provided. Stable since 1.0.0.

Glue for usage of the [`write!`](../../macros/write-macro.md) macro with implementors of this trait.

This method should generally not be invoked manually, but rather through
the [`write!`](../../macros/write-macro.md) macro itself.

## Errors

This function will return an instance of [`Error`](../error-struct.md) on error. Please see
[write_str](write-str-and-write-char.md#write_str) for details.

## Examples

```rust
use std::fmt::{Error, Write};

fn writer<W: Write>(f: &mut W, s: &str) -> Result<(), Error> {
    f.write_fmt(format_args!("{s}"))
}

let mut buf = String::new();
writer(&mut buf, "world")?;
assert_eq!(&buf, "world");
# std::fmt::Result::Ok(())
```

Source: [`fmt`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/mod.rs#L214).
