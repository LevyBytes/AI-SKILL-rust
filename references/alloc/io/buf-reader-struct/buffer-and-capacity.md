# `BufReader`: inspecting the internal buffer with `buffer` and `capacity`

## `buffer`

```rust
pub fn buffer(&self) -> &[u8]
```

`impl<R: ?Sized> BufReader<R>`. Stable since 1.37.0.

Returns a reference to the internally buffered data.

Unlike [`fill_buf`](../buf-read-trait/fill-buf-and-consume.md#fill_buf), this will not attempt to fill the buffer if it is empty.

### Examples

```rust,no_run
use std::io::{BufReader, BufRead};
use std::fs::File;

fn main() -> std::io::Result<()> {
    let f = File::open("log.txt")?;
    let mut reader = BufReader::new(f);
    assert!(reader.buffer().is_empty());

    if reader.fill_buf()?.len() > 0 {
        assert!(!reader.buffer().is_empty());
    }
    Ok(())
}
```

## `capacity`

```rust
pub fn capacity(&self) -> usize
```

`impl<R: ?Sized> BufReader<R>`. Stable since 1.46.0.

Returns the number of bytes the internal buffer can hold at once.

### Examples

```rust,no_run
use std::io::{BufReader, BufRead};
use std::fs::File;

fn main() -> std::io::Result<()> {
    let f = File::open("log.txt")?;
    let mut reader = BufReader::new(f);

    let capacity = reader.capacity();
    let buffer = reader.fill_buf()?;
    assert!(buffer.len() <= capacity);
    Ok(())
}
```

Source: [`bufreader.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/buffered/bufreader.rs#L235).
