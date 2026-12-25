# `Take`: reaching the reader with `into_inner`, `get_ref` and `get_mut`

## `into_inner`

```rust
pub fn into_inner(self) -> T
```

`impl<T> Take<T>`. Stable since 1.15.0.

Consumes the `Take`, returning the wrapped reader.

### Examples

```rust,no_run
use std::io;
use std::io::prelude::*;
use std::fs::File;

fn main() -> io::Result<()> {
    let mut file = File::open("foo.txt")?;

    let mut buffer = [0; 5];
    let mut handle = file.take(5);
    handle.read(&mut buffer)?;

    let file = handle.into_inner();
    Ok(())
}
```

## `get_ref`

```rust
pub fn get_ref(&self) -> &T
```

`impl<T> Take<T>`. Stable since 1.20.0.

Gets a reference to the underlying reader.

Care should be taken to avoid modifying the internal I/O state of the
underlying reader as doing so may corrupt the internal limit of this
`Take`.

### Examples

```rust,no_run
use std::io;
use std::io::prelude::*;
use std::fs::File;

fn main() -> io::Result<()> {
    let mut file = File::open("foo.txt")?;

    let mut buffer = [0; 5];
    let mut handle = file.take(5);
    handle.read(&mut buffer)?;

    let file = handle.get_ref();
    Ok(())
}
```

## `get_mut`

```rust
pub fn get_mut(&mut self) -> &mut T
```

`impl<T> Take<T>`. Stable since 1.20.0.

Gets a mutable reference to the underlying reader.

Care should be taken to avoid modifying the internal I/O state of the
underlying reader as doing so may corrupt the internal limit of this
`Take`.

### Examples

```rust,no_run
use std::io;
use std::io::prelude::*;
use std::fs::File;

fn main() -> io::Result<()> {
    let mut file = File::open("foo.txt")?;

    let mut buffer = [0; 5];
    let mut handle = file.take(5);
    handle.read(&mut buffer)?;

    let file = handle.get_mut();
    Ok(())
}
```

Source: [`util.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/util.rs#L578).
