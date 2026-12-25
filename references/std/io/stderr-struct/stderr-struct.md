# `std::io::Stderr` struct

`std::io::Stderr`.

```rust
pub struct Stderr { /* private fields */ }
```

Stable since 1.0.0.

A handle to the standard error stream of a process.

For more information, see the [`io::stderr`](../stderr-function.md) method.

## Note: Windows Portability Considerations

[Windows console: writing bytes that are no valid UTF-8 fails](../stderr-function.md#note-windows-portability-considerations).

[Windows without a console: the handle is null](../stdin-function.md#note-windows-portability-considerations).

## Trait implementations

```rust
impl UnwindSafe for Stderr
impl RefUnwindSafe for Stderr
impl Debug for Stderr
impl Write for Stderr
impl Write for &Stderr
impl IsTerminal for Stderr
impl StdioExt for Stderr
impl AsHandle for Stderr
impl AsRawHandle for Stderr
impl AsRawFd for Stderr
impl AsFd for Stderr
impl From<Stderr> for Stdio
```

Source: [`stdio.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/io/stdio.rs#L928).
