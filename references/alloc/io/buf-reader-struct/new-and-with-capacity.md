# `BufReader`: creating one with `new` and `with_capacity`

## `new`

```rust
pub fn new(inner: R) -> BufReader<R>
```

`impl<R: Read> BufReader<R>`. Stable since 1.0.0.

Creates a new `BufReader<R>` with a default buffer capacity. The default is currently 8 KiB,
but may change in the future.

### Examples

```rust,no_run
use std::io::BufReader;
use std::fs::File;

fn main() -> std::io::Result<()> {
    let f = File::open("log.txt")?;
    let reader = BufReader::new(f);
    Ok(())
}
```

## `with_capacity`

```rust
pub fn with_capacity(capacity: usize, inner: R) -> BufReader<R>
```

`impl<R: Read> BufReader<R>`. Stable since 1.0.0.

Creates a new `BufReader<R>` with the specified buffer capacity.

### Examples

Creating a buffer with ten bytes of capacity:

```rust,no_run
use std::io::BufReader;
use std::fs::File;

fn main() -> std::io::Result<()> {
    let f = File::open("log.txt")?;
    let reader = BufReader::with_capacity(10, f);
    Ok(())
}
```

Source: [`bufreader.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/buffered/bufreader.rs#L78).
