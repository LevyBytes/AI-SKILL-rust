# `Seek`: `stream_position`

```rust
fn stream_position(&mut self) -> Result<u64>
```

Provided. Stable since 1.51.0.

Returns the current seek position from the start of the stream.

This is equivalent to `self.seek(SeekFrom::Current(0))`.

## Example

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

Source: [`seek.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/seek.rs#L146).
