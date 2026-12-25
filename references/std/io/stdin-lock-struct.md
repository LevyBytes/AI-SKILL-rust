# `std::io::StdinLock` struct

```rust
#[must_use = "if unused stdin will immediately unlock"]
pub struct StdinLock<'a> { /* private fields */ }
```

`std::io::StdinLock`. Stable since 1.0.0.

A locked reference to the [`Stdin`](stdin-struct/stdin-struct.md) handle.

This handle implements both the [`Read`](../../alloc/io/read-trait/read-trait.md) and [`BufRead`](../../alloc/io/buf-read-trait/buf-read-trait.md) traits, and
is constructed via the [`Stdin::lock`](stdin-struct/lock.md) method.

#### Note: Windows Portability Considerations

[Windows console: reading bytes that are no valid UTF-8 fails](stdin-function.md#note-windows-portability-considerations).

[Windows without a console: the handle is null](stdin-function.md#note-windows-portability-considerations).

## Examples

```rust,no_run
use std::io::{self, BufRead};

fn main() -> io::Result<()> {
    let mut buffer = String::new();
    let stdin = io::stdin(); // We get `Stdin` here.
    {
        let mut handle = stdin.lock(); // We get `StdinLock` here.
        handle.read_line(&mut buffer)?;
    } // `StdinLock` is dropped here.
    Ok(())
}
```

## Trait implementations

```rust
impl Read for StdinLock<'_>
impl BufRead for StdinLock<'_>
impl Debug for StdinLock<'_>
impl IsTerminal for StdinLock<'_>
impl StdioExt for StdinLock<'_>
impl<'a> AsHandle for StdinLock<'a>
impl<'a> AsRawHandle for StdinLock<'a>
impl<'a> AsRawFd for StdinLock<'a>
impl<'a> AsFd for StdinLock<'a>
```

Source: [`stdio.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/io/stdio.rs#L310).
