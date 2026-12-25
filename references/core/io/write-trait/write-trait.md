# `std::io::Write` trait

`std::io::Write`, also `core::io::Write`.

```rust
pub trait Write
```

Stable since 1.0.0.

A trait for objects which are byte-oriented sinks.

Implementors of the `Write` trait are sometimes called 'writers'.

Writers are defined by two required methods, [`write`](write.md) and [`flush`](flush.md):

* The [`write`](write.md) method will attempt to write some data into the object,
  returning how many bytes were successfully written.

* The [`flush`](flush.md) method is useful for adapters and explicit buffers
  themselves for ensuring that all buffered data has been pushed out to the
  'true sink'.

Writers are intended to be composable with one another. Many implementors
throughout [`std::io`](../io-and-prelude-modules.md) take and provide types which implement the `Write`
trait.

## Examples

```rust,no_run
use std::io::prelude::*;
use std::fs::File;

fn main() -> std::io::Result<()> {
    let data = b"some bytes";

    let mut pos = 0;
    let mut buffer = File::create("foo.txt")?;

    while pos < data.len() {
        let bytes_written = buffer.write(&data[pos..])?;
        pos += bytes_written;
    }
    Ok(())
}
```

The trait also provides convenience methods like [`write_all`](write-all.md), which calls
`write` in a loop until its entire input has been written.

Source: [`write.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/write.rs#L52).
