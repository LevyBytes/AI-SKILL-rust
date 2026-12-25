# `std::io::IntoInnerError` struct

`std::io::IntoInnerError`, also `alloc::io::IntoInnerError`.

```rust
pub struct IntoInnerError<W>(/* private fields */);
```

Stable since 1.0.0.

An error returned by [`BufWriter::into_inner`](../buf-writer-struct/into-inner-and-into-parts.md#into_inner) which combines an error that
happened while writing out the buffer, and the buffered writer object
which may be used to recover from the condition.

## Examples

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
        // Here, e is an IntoInnerError
        panic!("An error occurred");
    }
};
```

## Trait implementations

```rust
impl<W: Debug> Debug for IntoInnerError<W>
impl<W> From<IntoInnerError<W>> for Error
impl<W: Send + Debug> Error for IntoInnerError<W>
impl<W> Display for IntoInnerError<W>
```

Source: [`buffered`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/buffered/mod.rs#L44).
