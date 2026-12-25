# `BufWriter`: getting the writer back with `into_inner` and `into_parts`

## `into_inner`

```rust
pub fn into_inner(self) -> Result<W, IntoInnerError<BufWriter<W>>>
```

`impl<W: Write> BufWriter<W>`. Stable since 1.0.0.

Unwraps this `BufWriter<W>`, returning the underlying writer.

The buffer is written out before returning the writer.

### Errors

An [`Err`](../../../core/result/result-enum/result-enum.md) will be returned if an error occurs while flushing the buffer.

### Examples

```rust,no_run
use std::io::BufWriter;
use std::net::TcpStream;

# #[expect(unused_mut)]
let mut buffer = BufWriter::new(TcpStream::connect("127.0.0.1:34254").unwrap());

// unwrap the TcpStream and flush the buffer
let stream = buffer.into_inner().unwrap();
```

## `into_parts`

```rust
pub fn into_parts(self) -> (W, Result<Vec<u8>, WriterPanicked>)
```

`impl<W: Write> BufWriter<W>`. Stable since 1.56.0.

Disassembles this `BufWriter<W>`, returning the underlying writer, and any buffered but
unwritten data.

If the underlying writer panicked, it is not known what portion of the data was written.
In this case, we return `WriterPanicked` for the buffered data (from which the buffer
contents can still be recovered).

`into_parts` makes no attempt to flush data and cannot fail.

### Examples

```rust
use std::io::{BufWriter, Write};

let mut buffer = [0u8; 10];
let mut stream = BufWriter::new(buffer.as_mut());
write!(stream, "too much data").unwrap();
stream.flush().expect_err("it doesn't fit");
let (recovered_writer, buffered_data) = stream.into_parts();
assert_eq!(recovered_writer.len(), 0);
assert_eq!(&buffered_data.unwrap(), b"ata");
```

Source: [`bufwriter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/buffered/bufwriter.rs#L156).
