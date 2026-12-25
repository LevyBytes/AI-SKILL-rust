# `Result`: handling the `unused_must_use` warning

## Results must be used

A common problem with using return values to indicate errors is
that it is easy to ignore the return value, thus failing to handle
the error. [`Result`](result-enum/result-enum.md) is annotated with the `#[must_use]` attribute,
which will cause the compiler to issue a warning when a Result
value is ignored. This makes [`Result`](result-enum/result-enum.md) especially useful with
functions that may encounter errors but don't otherwise return a
useful value.

Consider the [`write_all`](../io/write-trait/write-all.md) method defined for I/O types
by the [`Write`](../io/write-trait/write-trait.md) trait:

```rust
use std::io;

trait Write {
    fn write_all(&mut self, bytes: &[u8]) -> Result<(), io::Error>;
}
```

*Note: The actual definition of [`Write`](../io/write-trait/write-trait.md) uses [`io::Result`](../io/result-alias.md), which
is just a synonym for [`Result<T, io::Error>`](result-enum/result-enum.md).*

This method doesn't produce a value, but the write may
fail. It's crucial to handle the error case, and *not* write
something like this:

```rust,no_run
# #![allow(unused_must_use)] // \o/
use std::fs::File;
use std::io::prelude::*;

let mut file = File::create("valuable_data.txt").unwrap();
// If `write_all` errors, then we'll never know, because the return
// value is ignored.
file.write_all(b"important message");
```

If you *do* write that in Rust, the compiler will give you a
warning (by default, controlled by the `unused_must_use` lint).

You might instead, if you don't want to handle the error, simply
assert success with [`expect`](result-enum/expect.md). This will panic if the
write fails, providing a message explaining why the write was expected
to succeed:

```rust,no_run
use std::fs::File;
use std::io::prelude::*;

let mut file = File::create("valuable_data.txt").unwrap();
file.write_all(b"important message").expect("writing to the file should succeed");
```

You might also simply assert success:

```rust,no_run
# use std::fs::File;
# use std::io::prelude::*;
# let mut file = File::create("valuable_data.txt").unwrap();
assert!(file.write_all(b"important message").is_ok());
```

Or propagate the error up the call stack with [`?`](../ops/early-return/try-trait/try-trait.md):

```rust
# use std::fs::File;
# use std::io::prelude::*;
# use std::io;
# #[allow(dead_code)]
fn write_message() -> io::Result<()> {
    let mut file = File::create("valuable_data.txt")?;
    file.write_all(b"important message")?;
    Ok(())
}
```

Source: [`result.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/result.rs).
