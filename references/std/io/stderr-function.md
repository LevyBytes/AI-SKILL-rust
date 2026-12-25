# `std::io::stderr` function

```rust
#[must_use]
pub fn stderr() -> Stderr
```

`std::io::stderr`. Stable since 1.0.0.

Constructs a new handle to the standard error of the current process.

This handle is not buffered.

#### Note: Windows Portability Considerations

When operating in a console, the Windows implementation of this stream does not support
non-UTF-8 byte sequences. Attempting to write bytes that are not valid UTF-8 will return
an error.

[Windows without a console: the handle is null](stdin-function.md#note-windows-portability-considerations).

## Examples

Using implicit synchronization:

```rust,no_run
use std::io::{self, Write};

fn main() -> io::Result<()> {
    io::stderr().write_all(b"hello world")?;

    Ok(())
}
```

Using explicit synchronization:

```rust,no_run
use std::io::{self, Write};

fn main() -> io::Result<()> {
    let stderr = io::stderr();
    let mut handle = stderr.lock();

    handle.write_all(b"hello world")?;

    Ok(())
}
```

Source: [`stdio.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/io/stdio.rs#L1001).
