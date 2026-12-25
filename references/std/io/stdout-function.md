# `std::io::stdout` function

```rust
#[must_use]
pub fn stdout() -> Stdout
```

`std::io::stdout`. Stable since 1.0.0.

Constructs a new handle to the standard output of the current process.

Each handle returned is a reference to a shared global buffer whose access
is synchronized via a mutex. If you need more explicit control over
locking, see the [`Stdout::lock`](stdout-struct/lock.md) method.

By default, the handle is line-buffered when connected to a terminal, meaning
it flushes automatically when a newline (`\n`) is encountered. For immediate
output, you can manually call the [`flush`](../../core/io/write-trait/flush.md) method. When the handle goes out
of scope, the buffer is automatically flushed.

#### Note: Windows Portability Considerations

[Windows console: writing bytes that are no valid UTF-8 fails](stderr-function.md#note-windows-portability-considerations).

[Windows without a console: the handle is null](stdin-function.md#note-windows-portability-considerations).

## Examples

Using implicit synchronization:

```rust,no_run
use std::io::{self, Write};

fn main() -> io::Result<()> {
    io::stdout().write_all(b"hello world")?;

    Ok(())
}
```

Using explicit synchronization:

```rust,no_run
use std::io::{self, Write};

fn main() -> io::Result<()> {
    let stdout = io::stdout();
    let mut handle = stdout.lock();

    handle.write_all(b"hello world")?;

    Ok(())
}
```

Ensuring output is flushed immediately:

```rust,no_run
use std::io::{self, Write};

fn main() -> io::Result<()> {
    let mut stdout = io::stdout();
    stdout.write_all(b"hello, ")?;
    stdout.flush()?;                // Manual flush
    stdout.write_all(b"world!\n")?; // Automatically flushed
    Ok(())
}
```

Source: [`stdio.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/io/stdio.rs#L740).
