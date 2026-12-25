# `Chain`: reaching the two readers with `into_inner`, `get_ref` and `get_mut`

## `into_inner`

```rust
pub fn into_inner(self) -> (T, U)
```

`impl<T, U> Chain<T, U>`. Stable since 1.20.0.

Consumes the `Chain`, returning the wrapped readers.

### Examples

```rust,no_run
use std::io;
use std::io::prelude::*;
use std::fs::File;

fn main() -> io::Result<()> {
    let mut foo_file = File::open("foo.txt")?;
    let mut bar_file = File::open("bar.txt")?;

    let chain = foo_file.chain(bar_file);
    let (foo_file, bar_file) = chain.into_inner();
    Ok(())
}
```

## `get_ref`

```rust
pub fn get_ref(&self) -> (&T, &U)
```

`impl<T, U> Chain<T, U>`. Stable since 1.20.0.

Gets references to the underlying readers in this `Chain`.

Care should be taken to avoid modifying the internal I/O state of the
underlying readers as doing so may corrupt the internal state of this
`Chain`.

### Examples

```rust,no_run
use std::io;
use std::io::prelude::*;
use std::fs::File;

fn main() -> io::Result<()> {
    let mut foo_file = File::open("foo.txt")?;
    let mut bar_file = File::open("bar.txt")?;

    let chain = foo_file.chain(bar_file);
    let (foo_file, bar_file) = chain.get_ref();
    Ok(())
}
```

## `get_mut`

```rust
pub fn get_mut(&mut self) -> (&mut T, &mut U)
```

`impl<T, U> Chain<T, U>`. Stable since 1.20.0.

Gets mutable references to the underlying readers in this `Chain`.

Care should be taken to avoid modifying the internal I/O state of the
underlying readers as doing so may corrupt the internal state of this
`Chain`.

### Examples

```rust,no_run
use std::io;
use std::io::prelude::*;
use std::fs::File;

fn main() -> io::Result<()> {
    let mut foo_file = File::open("foo.txt")?;
    let mut bar_file = File::open("bar.txt")?;

    let mut chain = foo_file.chain(bar_file);
    let (foo_file, bar_file) = chain.get_mut();
    Ok(())
}
```

Source: [`util.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/util.rs#L383).
