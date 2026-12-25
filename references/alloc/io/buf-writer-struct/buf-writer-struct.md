# `std::io::BufWriter` struct

`std::io::BufWriter`, also `alloc::io::BufWriter`.

```rust
pub struct BufWriter<W: ?Sized + Write> { /* private fields */ }
```

Stable since 1.0.0.

Wraps a writer and buffers its output.

It can be excessively inefficient to work directly with something that
implements [`Write`](../../../core/io/write-trait/write-trait.md). For example, every call to
[`write`](../../../std/net/tcp-stream-struct/tcp-stream-struct.md) on [`TcpStream`](../../../std/net/tcp-stream-struct/tcp-stream-struct.md) results in a system call. A
`BufWriter<W>` keeps an in-memory buffer of data and writes it to an underlying
writer in large, infrequent batches.

`BufWriter<W>` can improve the speed of programs that make *small* and
*repeated* write calls to the same file or network socket. It does not
help when writing very large amounts at once, or writing just one or a few
times. It also provides no advantage when writing to a destination that is
in memory, like a [`Vec<u8>`](../../vec/vec-struct/vec-struct.md).

It is critical to call `flush` before `BufWriter<W>` is dropped. Though
dropping will attempt to flush the contents of the buffer, any errors
that happen in the process of dropping will be ignored. Calling `flush`
ensures that the buffer is empty and thus dropping will not even attempt
file operations.

## Examples

Let's write the numbers one through ten to a [`TcpStream`](../../../std/net/tcp-stream-struct/tcp-stream-struct.md):

```rust,no_run
use std::io::prelude::*;
use std::net::TcpStream;

let mut stream = TcpStream::connect("127.0.0.1:34254").unwrap();

for i in 0..10 {
    stream.write(&[i+1]).unwrap();
}
```

Because we're not buffering, we write each one in turn, incurring the
overhead of a system call per byte written. We can fix this with a
`BufWriter<W>`:

```rust,no_run
use std::io::prelude::*;
use std::io::BufWriter;
use std::net::TcpStream;

let mut stream = BufWriter::new(TcpStream::connect("127.0.0.1:34254").unwrap());

for i in 0..10 {
    stream.write(&[i+1]).unwrap();
}
stream.flush().unwrap();
```

By wrapping the stream with a `BufWriter<W>`, these ten writes are all grouped
together by the buffer and will all be written out in one system call when
the `stream` is flushed.

## Trait implementations

```rust
impl<W: ?Sized + Write> Write for BufWriter<W>
impl<W> Debug for BufWriter<W> where W: Debug + ?Sized + Write
impl<W: ?Sized + Write + Seek> Seek for BufWriter<W>
impl<W: ?Sized + Write> Drop for BufWriter<W>
```

Source: [`bufwriter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/buffered/bufwriter.rs#L70).
