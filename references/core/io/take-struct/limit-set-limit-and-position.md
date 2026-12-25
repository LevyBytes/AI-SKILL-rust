# `Take`: `limit`, `set_limit` and `position`

## `limit`

```rust
pub fn limit(&self) -> u64
```

`impl<T> Take<T>`. Stable since 1.0.0.

Returns the number of bytes that can be read before this instance will
return EOF.

### Note

This instance may reach `EOF` after reading fewer bytes than indicated by
this method if the underlying [`Read`](../../../alloc/io/read-trait/read-trait.md) instance reaches EOF.

### Examples

```rust,no_run
use std::io;
use std::io::prelude::*;
use std::fs::File;

fn main() -> io::Result<()> {
    let f = File::open("foo.txt")?;

    // read at most five bytes
    let handle = f.take(5);

    println!("limit: {}", handle.limit());
    Ok(())
}
```

## `position`

```rust
pub fn position(&self) -> u64
```

`impl<T> Take<T>`. Nightly-only: `seek_io_take_position`.

Returns the number of bytes read so far.

## `set_limit`

```rust
pub fn set_limit(&mut self, limit: u64)
```

`impl<T> Take<T>`. Stable since 1.27.0.

Sets the number of bytes that can be read before this instance will
return EOF. This is the same as constructing a new `Take` instance, so
the amount of bytes read and the previous limit value don't matter when
calling this method.

### Examples

```rust,no_run
use std::io;
use std::io::prelude::*;
use std::fs::File;

fn main() -> io::Result<()> {
    let f = File::open("foo.txt")?;

    // read at most five bytes
    let mut handle = f.take(5);
    handle.set_limit(10);

    assert_eq!(handle.limit(), 10);
    Ok(())
}
```

Source: [`util.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/util.rs#L517).
