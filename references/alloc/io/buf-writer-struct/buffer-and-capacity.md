# `BufWriter`: inspecting the internal buffer with `buffer` and `capacity`

## `buffer`

```rust
pub fn buffer(&self) -> &[u8]
```

`impl<W: ?Sized + Write> BufWriter<W>`. Stable since 1.37.0.

Returns a reference to the internally buffered data.

### Examples

```rust,no_run
use std::io::BufWriter;
use std::net::TcpStream;

let buf_writer = BufWriter::new(TcpStream::connect("127.0.0.1:34254").unwrap());

// See how many bytes are currently buffered
let bytes_buffered = buf_writer.buffer().len();
```

## `capacity`

```rust
pub fn capacity(&self) -> usize
```

`impl<W: ?Sized + Write> BufWriter<W>`. Stable since 1.46.0.

Returns the number of bytes the internal buffer can hold without flushing.

### Examples

```rust,no_run
use std::io::BufWriter;
use std::net::TcpStream;

let buf_writer = BufWriter::new(TcpStream::connect("127.0.0.1:34254").unwrap());

// Check the capacity of the inner buffer
let capacity = buf_writer.capacity();
// Calculate how many bytes can be written without flushing
let without_flush = capacity - buf_writer.buffer().len();
```

Source: [`bufwriter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/buffered/bufwriter.rs#L348).
