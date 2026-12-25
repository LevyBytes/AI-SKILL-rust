# `IntoInnerError`: recovering the writer with `into_inner` and `into_parts`

## `into_inner`

```rust
pub fn into_inner(self) -> W
```

`impl<W> IntoInnerError<W>`. Stable since 1.0.0.

Returns the buffered writer instance which generated the error.

The returned object can be used for error recovery, such as
re-inspecting the buffer.

### Examples

```rust,no_run
use std::io::BufWriter;
use std::net::TcpStream;

# #[expect(unused_mut)]
let mut stream = BufWriter::new(TcpStream::connect("127.0.0.1:34254").unwrap());

// do stuff with the stream

// we want to get our `TcpStream` back, so let's try:

let stream = match stream.into_inner() {
    Ok(s) => s,
    Err(e) => {
        // Here, e is an IntoInnerError, let's re-examine the buffer:
        let buffer = e.into_inner();

        // do stuff to try to recover

        // afterwards, let's just return the stream
        buffer.into_inner().unwrap()
    }
};
```

## `into_parts`

```rust
pub fn into_parts(self) -> (Error, W)
```

`impl<W> IntoInnerError<W>`. Stable since 1.55.0.

Consumes the [`IntoInnerError`](into-inner-error-struct.md) and returns the error which caused the call to
[`BufWriter::into_inner()`](../buf-writer-struct/into-inner-and-into-parts.md#into_inner) to fail, and the underlying writer.

This can be used to simply obtain ownership of the underlying error; it can also be used for
advanced error recovery.

### Example

```rust
use std::io::{BufWriter, ErrorKind, Write};

let mut not_enough_space = [0u8; 10];
let mut stream = BufWriter::new(not_enough_space.as_mut());
write!(stream, "this cannot be actually written").unwrap();
let into_inner_err = stream.into_inner().expect_err("now we discover it's too small");
let (err, recovered_writer) = into_inner_err.into_parts();
assert_eq!(err.kind(), ErrorKind::WriteZero);
assert_eq!(recovered_writer.buffer(), b"t be actually written");
```

Source: [`buffered`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/buffered/mod.rs#L126).
