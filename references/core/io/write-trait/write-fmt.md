# `std::io::Write`: `write_fmt`

```rust
fn write_fmt(&mut self, args: Arguments<'_>) -> Result<()>
```

Provided. Stable since 1.0.0.

Writes a formatted string into this writer, returning any error
encountered.

This method is primarily used to interface with the
[`format_args!()`](../../macros/format-args-and-const-format-args.md#format_args) macro, and it is rare that this should
explicitly be called. The [`write!()`](../../macros/write-macro.md) macro should be favored to
invoke this method instead.

This function internally uses the [`write_all`](write-all.md) method on
this trait and hence will continuously write data so long as no errors
are received. This also means that partial writes are not indicated in
this signature.

## Errors

This function will return any I/O error reported while formatting.

## Examples

```rust,no_run
use std::io::prelude::*;
use std::fs::File;

fn main() -> std::io::Result<()> {
    let mut buffer = File::create("foo.txt")?;

    // this call
    write!(buffer, "{:.*}", 2, 1.234567)?;
    // turns into this:
    buffer.write_fmt(format_args!("{:.*}", 2, 1.234567))?;
    Ok(())
}
```

Source: [`write.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/write.rs#L331).
