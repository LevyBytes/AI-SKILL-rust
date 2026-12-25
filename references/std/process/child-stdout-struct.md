# `std::process::ChildStdout` struct

`std::process::ChildStdout`.

```rust
pub struct ChildStdout { /* private fields */ }
```

Stable since 1.0.0.

A handle to a child process's standard output (stdout).

This struct is used in the [`stdout`](child-struct/child-struct.md) field on [`Child`](child-struct/child-struct.md).

When an instance of `ChildStdout` is [dropped](../../core/ops/drop-trait/drop-trait.md), the `ChildStdout`'s
underlying file handle will be closed.

## Trait implementations

```rust
impl AsRawFd for ChildStdout
impl IntoRawFd for ChildStdout
impl AsFd for ChildStdout
impl From<ChildStdout> for OwnedFd
impl From<OwnedFd> for ChildStdout
impl AsHandle for ChildStdout
impl From<ChildStdout> for OwnedHandle
impl AsRawHandle for ChildStdout
impl IntoRawHandle for ChildStdout
impl From<OwnedHandle> for ChildStdout
impl Read for ChildStdout
impl Debug for ChildStdout
impl From<ChildStdout> for Stdio
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L400).
