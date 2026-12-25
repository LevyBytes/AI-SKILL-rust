# `std::io::BufReader` struct

`std::io::BufReader`, also `alloc::io::BufReader`.

```rust
pub struct BufReader<R: ?Sized> { /* private fields */ }
```

Stable since 1.0.0.

The `BufReader<R>` struct adds buffering to any reader.

It can be excessively inefficient to work directly with a [`Read`](../read-trait/read-trait.md) instance.
For example, every call to [`read`](../../../std/net/tcp-stream-struct/tcp-stream-struct.md) on [`TcpStream`](../../../std/net/tcp-stream-struct/tcp-stream-struct.md)
results in a system call. A `BufReader<R>` performs large, infrequent reads on
the underlying [`Read`](../read-trait/read-trait.md) and maintains an in-memory buffer of the results.

`BufReader<R>` can improve the speed of programs that make *small* and
*repeated* read calls to the same file or network socket. It does not
help when reading very large amounts at once, or reading just one or a few
times. It also provides no advantage when reading from a source that is
already in memory, like a [`Vec<u8>`](../../vec/vec-struct/vec-struct.md).

When the `BufReader<R>` is dropped, the contents of its buffer will be
discarded. Creating multiple instances of a `BufReader<R>` on the same
stream can cause data loss. Reading from the underlying reader after
unwrapping the `BufReader<R>` with [`BufReader::into_inner`](into-inner.md) can also cause
data loss.

## Examples

```rust,no_run
use std::io::prelude::*;
use std::io::BufReader;
use std::fs::File;

fn main() -> std::io::Result<()> {
    let f = File::open("log.txt")?;
    let mut reader = BufReader::new(f);

    let mut line = String::new();
    let len = reader.read_line(&mut line)?;
    println!("First line is {len} bytes long");
    Ok(())
}
```

## Trait implementations

```rust
impl<R: ?Sized + Read> Read for BufReader<R>
impl<R: ?Sized + Read> BufRead for BufReader<R>
impl<R> Debug for BufReader<R> where R: ?Sized + Debug
impl<R: ?Sized + Seek> Seek for BufReader<R>
```

Source: [`bufreader.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/buffered/bufreader.rs#L55).
