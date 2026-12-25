# `BufWriter`: reaching the underlying writer with `get_ref` and `get_mut`

## `get_ref`

```rust
pub fn get_ref(&self) -> &W
```

`impl<W: ?Sized + Write> BufWriter<W>`. Stable since 1.0.0.

Gets a reference to the underlying writer.

### Examples

```rust,no_run
use std::io::BufWriter;
use std::net::TcpStream;

# #[expect(unused_mut)]
let mut buffer = BufWriter::new(TcpStream::connect("127.0.0.1:34254").unwrap());

// we can use reference just like buffer
let reference = buffer.get_ref();
```

## `get_mut`

```rust
pub fn get_mut(&mut self) -> &mut W
```

`impl<W: ?Sized + Write> BufWriter<W>`. Stable since 1.0.0.

Gets a mutable reference to the underlying writer.

It is inadvisable to directly write to the underlying writer.

### Examples

```rust,no_run
use std::io::BufWriter;
use std::net::TcpStream;

let mut buffer = BufWriter::new(TcpStream::connect("127.0.0.1:34254").unwrap());

// we can use reference just like buffer
let reference = buffer.get_mut();
```

Source: [`bufwriter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/buffered/bufwriter.rs#L310).
