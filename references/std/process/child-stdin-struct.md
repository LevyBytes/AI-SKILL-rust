# `std::process::ChildStdin` struct

`std::process::ChildStdin`.

```rust
pub struct ChildStdin { /* private fields */ }
```

Stable since 1.0.0.

A handle to a child process's standard input (stdin).

This struct is used in the [`stdin`](child-struct/child-struct.md) field on [`Child`](child-struct/child-struct.md).

When an instance of `ChildStdin` is [dropped](../../core/ops/drop-trait/drop-trait.md), the `ChildStdin`'s underlying
file handle will be closed. If the child process was blocked on input prior
to being dropped, it will become unblocked after dropping.

## Trait implementations

```rust
impl AsRawFd for ChildStdin
impl IntoRawFd for ChildStdin
impl AsFd for ChildStdin
impl From<ChildStdin> for OwnedFd
impl From<OwnedFd> for ChildStdin
impl AsHandle for ChildStdin
impl From<ChildStdin> for OwnedHandle
impl AsRawHandle for ChildStdin
impl IntoRawHandle for ChildStdin
impl From<OwnedHandle> for ChildStdin
impl Write for ChildStdin
impl Write for &ChildStdin
impl Debug for ChildStdin
impl From<ChildStdin> for Stdio
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L314).
