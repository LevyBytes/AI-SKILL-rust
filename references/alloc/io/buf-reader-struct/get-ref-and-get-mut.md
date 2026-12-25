# `BufReader`: reaching the underlying reader with `get_ref` and `get_mut`

## `get_ref`

```rust
pub fn get_ref(&self) -> &R
```

`impl<R: ?Sized> BufReader<R>`. Stable since 1.0.0.

Gets a reference to the underlying reader.

It is inadvisable to directly read from the underlying reader.

### Examples

```rust,no_run
use std::io::BufReader;
use std::fs::File;

fn main() -> std::io::Result<()> {
    let f1 = File::open("log.txt")?;
    let reader = BufReader::new(f1);

    let f2 = reader.get_ref();
    Ok(())
}
```

## `get_mut`

```rust
pub fn get_mut(&mut self) -> &mut R
```

`impl<R: ?Sized> BufReader<R>`. Stable since 1.0.0.

Gets a mutable reference to the underlying reader.

It is inadvisable to directly read from the underlying reader.

### Examples

```rust,no_run
use std::io::BufReader;
use std::fs::File;

fn main() -> std::io::Result<()> {
    let f1 = File::open("log.txt")?;
    let mut reader = BufReader::new(f1);

    let f2 = reader.get_mut();
    Ok(())
}
```

Source: [`bufreader.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/buffered/bufreader.rs#L184).
