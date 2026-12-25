# `Read`: `read_exact`

```rust
fn read_exact(&mut self, buf: &mut [u8]) -> Result<()>
```

Provided. Stable since 1.6.0.

Reads the exact number of bytes required to fill `buf`.

This function reads as many bytes as necessary to completely fill the
specified buffer `buf`.

*Implementations* of this method can make no assumptions about the contents of `buf` when
this function is called. It is recommended that implementations only write data to `buf`
instead of reading its contents. The documentation on [`read`](read.md) has a more detailed
explanation of this subject.

## Errors

If this function encounters an error of the kind
[`ErrorKind::Interrupted`](../../../core/io/error-kind-enum/error-kind-enum.md) then the error is ignored and the operation
will continue.

If this function encounters an "end of file" before completely filling
the buffer, it returns an error of the kind [`ErrorKind::UnexpectedEof`](../../../core/io/error-kind-enum/error-kind-enum.md).
The contents of `buf` are unspecified in this case.

If any other read error is encountered then this function immediately
returns. The contents of `buf` are unspecified in this case.

If this function returns an error, it is unspecified how many bytes it
has read, but it will never read more than would be necessary to
completely fill the buffer.

## Examples

`File`s implement `Read`:

```rust,no_run
use std::io;
use std::io::prelude::*;
use std::fs::File;

fn main() -> io::Result<()> {
    let mut f = File::open("foo.txt")?;
    let mut buffer = [0; 10];

    // read exactly 10 bytes
    f.read_exact(&mut buffer)?;
    Ok(())
}
```

Source: [`read.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/read.rs#L396).
