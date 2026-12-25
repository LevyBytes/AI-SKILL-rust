# `std::io::StdoutLock` struct

```rust
#[must_use = "if unused stdout will immediately unlock"]
pub struct StdoutLock<'a> { /* private fields */ }
```

`std::io::StdoutLock`. Stable since 1.0.0.

A locked reference to the [`Stdout`](stdout-struct/stdout-struct.md) handle.

This handle implements the [`Write`](../../core/io/write-trait/write-trait.md) trait, and is constructed via
the [`Stdout::lock`](stdout-struct/lock.md) method. See its documentation for more.

[Line buffering in a terminal, and when to call `flush`](stdout-function.md).

## Note: Windows Portability Considerations

[Windows console: writing bytes that are no valid UTF-8 fails](stderr-function.md#note-windows-portability-considerations).

[Windows without a console: the handle is null](stdin-function.md#note-windows-portability-considerations).

## Trait implementations

```rust
impl UnwindSafe for StdoutLock<'_>
impl RefUnwindSafe for StdoutLock<'_>
impl Write for StdoutLock<'_>
impl Debug for StdoutLock<'_>
impl IsTerminal for StdoutLock<'_>
impl StdioExt for StdoutLock<'_>
impl<'a> AsHandle for StdoutLock<'a>
impl<'a> AsRawHandle for StdoutLock<'a>
impl<'a> AsRawFd for StdoutLock<'a>
impl<'a> AsFd for StdoutLock<'a>
```

Source: [`stdio.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/io/stdio.rs#L664).
