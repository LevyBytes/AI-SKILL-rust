# `std::io::Stdout` struct

`std::io::Stdout`.

```rust
pub struct Stdout { /* private fields */ }
```

Stable since 1.0.0.

A handle to the global standard output stream of the current process.

Each handle shares a global buffer of data to be written to the standard
output stream. Access is also synchronized via a lock and explicit control
over locking is available via the [`lock`](lock.md) method.

[Line buffering in a terminal, and when to call `flush`](../stdout-function.md).

Created by the [`io::stdout`](../stdout-function.md) method.

## Note: Windows Portability Considerations

[Windows console: writing bytes that are no valid UTF-8 fails](../stderr-function.md#note-windows-portability-considerations).

[Windows without a console: the handle is null](../stdin-function.md#note-windows-portability-considerations).

## Trait implementations

```rust
impl UnwindSafe for Stdout
impl RefUnwindSafe for Stdout
impl Debug for Stdout
impl Write for Stdout
impl Write for &Stdout
impl IsTerminal for Stdout
impl StdioExt for Stdout
impl AsHandle for Stdout
impl AsRawHandle for Stdout
impl AsRawFd for Stdout
impl AsFd for Stdout
impl From<Stdout> for Stdio
```

Source: [`stdio.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/io/stdio.rs#L632).
