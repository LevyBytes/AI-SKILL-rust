# `std::process::ChildStderr` struct

`std::process::ChildStderr`.

```rust
pub struct ChildStderr { /* private fields */ }
```

Stable since 1.0.0.

A handle to a child process's stderr.

This struct is used in the [`stderr`](child-struct/child-struct.md) field on [`Child`](child-struct/child-struct.md).

When an instance of `ChildStderr` is [dropped](../../core/ops/drop-trait/drop-trait.md), the `ChildStderr`'s
underlying file handle will be closed.

## Trait implementations

```rust
impl AsRawFd for ChildStderr
impl IntoRawFd for ChildStderr
impl AsFd for ChildStderr
impl From<ChildStderr> for OwnedFd
impl From<OwnedFd> for ChildStderr
impl AsHandle for ChildStderr
impl From<ChildStderr> for OwnedHandle
impl AsRawHandle for ChildStderr
impl IntoRawHandle for ChildStderr
impl From<OwnedHandle> for ChildStderr
impl Read for ChildStderr
impl Debug for ChildStderr
impl From<ChildStderr> for Stdio
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L470).
