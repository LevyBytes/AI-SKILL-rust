# `std::io::Stdin` struct

`std::io::Stdin`.

```rust
pub struct Stdin { /* private fields */ }
```

Stable since 1.0.0.

A handle to the standard input stream of a process.

Each handle is a shared reference to a global buffer of input data to this
process. A handle can be `lock`'d to gain full access to [`BufRead`](../../../alloc/io/buf-read-trait/buf-read-trait.md) methods
(e.g., `.lines()`). Reads to this handle are otherwise locked with respect
to other reads.

This handle implements the `Read` trait, but beware that concurrent reads
of `Stdin` must be executed with care.

Created by the [`io::stdin`](../stdin-function.md) method.

#### Note: Windows Portability Considerations

[Windows console: reading bytes that are no valid UTF-8 fails](../stdin-function.md#note-windows-portability-considerations).

[Windows without a console: the handle is null](../stdin-function.md#note-windows-portability-considerations).

## Examples

```rust,no_run
use std::io;

fn main() -> io::Result<()> {
    let mut buffer = String::new();
    let stdin = io::stdin(); // We get `Stdin` here.
    stdin.read_line(&mut buffer)?;
    Ok(())
}
```

## Trait implementations

```rust
impl Debug for Stdin
impl Read for Stdin
impl Read for &Stdin
impl IsTerminal for Stdin
impl StdioExt for Stdin
impl AsHandle for Stdin
impl AsRawHandle for Stdin
impl AsRawFd for Stdin
impl AsFd for Stdin
```

Source: [`stdio.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/io/stdio.rs#L271).
