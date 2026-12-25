# `BufReader`: seeking with `Seek` and `seek_relative`

## `seek_relative`

```rust
pub fn seek_relative(&mut self, offset: i64) -> Result<()>
```

`impl<R: ?Sized + Seek> BufReader<R>`. Stable since 1.53.0.

Seeks relative to the current position. If the new position lies within the buffer,
the buffer will not be flushed, allowing for more efficient seeks.
This method does not return the location of the underlying reader, so the caller
must track this information themselves if it is required.

## `Seek` for `BufReader<R>`

```rust
impl<R: ?Sized + Seek> Seek for BufReader<R> {
    fn seek(&mut self, pos: SeekFrom) -> Result<u64>;
    fn stream_position(&mut self) -> Result<u64>;
    fn seek_relative(&mut self, offset: i64) -> Result<()>;
}
```

Stable since 1.0.0.

### `seek`

Seek to an offset, in bytes, in the underlying reader.

The position used for seeking with [`SeekFrom::Current(_)`](../../../core/io/seek-from-enum.md) is the
position the underlying reader would be at if the `BufReader<R>` had no
internal buffer.

Seeking always discards the internal buffer, even if the seek position
would otherwise fall within it. This guarantees that calling
[`BufReader::into_inner()`](into-inner.md) immediately after a seek yields the underlying reader
at the same position.

To seek without discarding the internal buffer, use [`BufReader::seek_relative`](#seek_relative).

See [`std::io::Seek`](../../../core/io/seek-trait/seek-trait.md) for more details.

Note: In the edge case where you're seeking with [`SeekFrom::Current(n)`](../../../core/io/seek-from-enum.md)
where `n` minus the internal buffer length overflows an `i64`, two
seeks will be performed instead of one. If the second seek returns
[`Err`](../../../core/result/result-enum/result-enum.md), the underlying reader will be left at the same position it would
have if you called `seek` with [`SeekFrom::Current(0)`](../../../core/io/seek-from-enum.md).

### `stream_position`

Returns the current seek position from the start of the stream.

The value returned is equivalent to `self.seek(SeekFrom::Current(0))`
but does not flush the internal buffer. Due to this optimization the
function does not guarantee that calling `.into_inner()` immediately
afterwards will yield the underlying reader at the same position. Use
[`BufReader::seek`](#seek) instead if you require that guarantee.

#### Panics

This function will panic if the position of the inner reader is smaller
than the amount of buffered data. That can happen if the inner reader
has an incorrect implementation of [`Seek::stream_position`](../../../core/io/seek-trait/stream-position.md), or if the
position has gone out of sync due to calling [`Seek::seek`](../../../core/io/seek-trait/seek-seek-relative-and-rewind.md) directly on
the underlying reader.

#### Example

```rust,no_run
use std::{
    io::{self, BufRead, BufReader, Seek},
    fs::File,
};

fn main() -> io::Result<()> {
    let mut f = BufReader::new(File::open("foo.txt")?);

    let before = f.stream_position()?;
    f.read_line(&mut String::new())?;
    let after = f.stream_position()?;

    println!("The first line was {} bytes long", after - before);
    Ok(())
}
```

### `seek_relative`

Seeks relative to the current position.

If the new position lies within the buffer, the buffer will not be
flushed, allowing for more efficient seeks. This method does not return
the location of the underlying reader, so the caller must track this
information themselves if it is required.

Source: [`bufreader.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/buffered/bufreader.rs#L314).
