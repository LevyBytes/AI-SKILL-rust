# `std::io::Seek` trait

`std::io::Seek`, also `core::io::Seek`.

```rust
pub trait Seek
```

Stable since 1.0.0.

The `Seek` trait provides a cursor which can be moved within a stream of
bytes.

The stream typically has a fixed size, allowing seeking relative to either
end or the current offset.

## Examples

`File`s implement `Seek`:

```rust,no_run
use std::io;
use std::io::prelude::*;
use std::fs::File;
use std::io::SeekFrom;

fn main() -> io::Result<()> {
    let mut f = File::open("foo.txt")?;

    // move the cursor 42 bytes from the start of the file
    f.seek(SeekFrom::Start(42))?;
    Ok(())
}
```

Source: [`seek.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/seek.rs#L29).
