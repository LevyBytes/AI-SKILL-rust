# `std::process::Stdio` struct

`std::process::Stdio`.

```rust
pub struct Stdio(/* private fields */);
```

Stable since 1.0.0.

Describes what to do with a standard I/O stream for a child process when
passed to the [`stdin`](../command-struct/stdin-stdout-and-stderr.md#stdin), [`stdout`](../command-struct/stdin-stdout-and-stderr.md#stdout), and [`stderr`](../command-struct/stdin-stdout-and-stderr.md#stderr) methods of [`Command`](../command-struct/command-struct.md).

## Trait implementations

```rust
impl FromRawFd for Stdio
impl From<OwnedFd> for Stdio
impl FromRawHandle for Stdio
impl From<OwnedHandle> for Stdio
impl Debug for Stdio
impl From<ChildStdin> for Stdio
impl From<ChildStdout> for Stdio
impl From<ChildStderr> for Stdio
impl From<File> for Stdio
impl From<Stdout> for Stdio
impl From<Stderr> for Stdio
impl From<PipeWriter> for Stdio
impl From<PipeReader> for Stdio
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L1544).
