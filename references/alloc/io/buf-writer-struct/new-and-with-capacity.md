# `BufWriter`: creating one with `new` and `with_capacity`

## `new`

```rust
pub fn new(inner: W) -> BufWriter<W>
```

`impl<W: Write> BufWriter<W>`. Stable since 1.0.0.

Creates a new `BufWriter<W>` with a default buffer capacity. The default is currently 8 KiB,
but may change in the future.

### Examples

```rust,no_run
use std::io::BufWriter;
use std::net::TcpStream;

# #[expect(unused_mut)]
let mut buffer = BufWriter::new(TcpStream::connect("127.0.0.1:34254").unwrap());
```

## `with_capacity`

```rust
pub fn with_capacity(capacity: usize, inner: W) -> BufWriter<W>
```

`impl<W: Write> BufWriter<W>`. Stable since 1.0.0.

Creates a new `BufWriter<W>` with at least the specified buffer capacity.

### Examples

Creating a buffer with a buffer of at least a hundred bytes.

```rust,no_run
use std::io::BufWriter;
use std::net::TcpStream;

let stream = TcpStream::connect("127.0.0.1:34254").unwrap();
# #[expect(unused_mut)]
let mut buffer = BufWriter::with_capacity(100, stream);
```

Source: [`bufwriter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/buffered/bufwriter.rs#L98).
