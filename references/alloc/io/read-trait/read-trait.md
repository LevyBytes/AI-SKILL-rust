# `std::io::Read` trait

`std::io::Read`, also `alloc::io::Read`.

```rust
pub trait Read
```

Stable since 1.0.0.

The `Read` trait allows for reading bytes from a source.

Implementors of the `Read` trait are called 'readers'.

Readers are defined by one required method, [`read()`](read.md). Each call to [`read()`](read.md)
will attempt to pull bytes from this source into a provided buffer. A
number of other methods are implemented in terms of [`read()`](read.md), giving
implementors a number of ways to read bytes while only needing to implement
a single method.

Readers are intended to be composable with one another. Many implementors
throughout [`std::io`](../module-and-read-and-write.md) take and provide types which implement the `Read`
trait.

Please note that each call to [`read()`](read.md) may involve a system call, and
therefore, using something that implements [`BufRead`](../buf-read-trait/buf-read-trait.md), such as
`BufReader`, will be more efficient.

Repeated calls to the reader use the same cursor, so for example
calling `read_to_end` twice on a `File` will only return the file's
contents once. It's recommended to first call `rewind()` in that case.

## Examples

`File`s implement `Read`:

```rust,no_run
use std::io;
use std::io::prelude::*;
use std::fs::File;

fn main() -> io::Result<()> {
    let mut f = File::open("foo.txt")?;
    let mut buffer = [0; 10];

    // read up to 10 bytes
    f.read(&mut buffer)?;

    let mut buffer = Vec::new();
    // read the whole file
    f.read_to_end(&mut buffer)?;

    // read into a String, so that you don't need to do the conversion.
    let mut buffer = String::new();
    f.read_to_string(&mut buffer)?;

    // and more! See the other methods for more details.
    Ok(())
}
```

Read from [`&str`](../../../core/primitive-types/str-type/str-type.md) because [`&[u8]`](../../../core/primitive-types/slice-type/slice-type.md) implements `Read`:

```rust,no_run
# use std::io;
use std::io::prelude::*;

fn main() -> io::Result<()> {
    let mut b = "This string will be read".as_bytes();
    let mut buffer = [0; 10];

    // read up to 10 bytes
    b.read(&mut buffer)?;

    // etc... it works exactly as a File does!
    Ok(())
}
```

Source: [`read.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/read.rs#L87).
