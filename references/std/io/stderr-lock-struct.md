# `std::io::StderrLock` struct

```rust
#[must_use = "if unused stderr will immediately unlock"]
pub struct StderrLock<'a> { /* private fields */ }
```

`std::io::StderrLock`. Stable since 1.0.0.

A locked reference to the [`Stderr`](stderr-struct/stderr-struct.md) handle.

This handle implements the [`Write`](../../core/io/write-trait/write-trait.md) trait and is constructed via
the [`Stderr::lock`](stderr-struct/lock.md) method. See its documentation for more.

## Note: Windows Portability Considerations

[Windows console: writing bytes that are no valid UTF-8 fails](stderr-function.md#note-windows-portability-considerations).

[Windows without a console: the handle is null](stdin-function.md#note-windows-portability-considerations).

## Trait implementations

```rust
impl UnwindSafe for StderrLock<'_>
impl RefUnwindSafe for StderrLock<'_>
impl Write for StderrLock<'_>
impl Debug for StderrLock<'_>
impl IsTerminal for StderrLock<'_>
impl StdioExt for StderrLock<'_>
impl<'a> AsHandle for StderrLock<'a>
impl<'a> AsRawHandle for StderrLock<'a>
impl<'a> AsRawFd for StderrLock<'a>
impl<'a> AsFd for StderrLock<'a>
```

Source: [`stdio.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/io/stdio.rs#L950).
