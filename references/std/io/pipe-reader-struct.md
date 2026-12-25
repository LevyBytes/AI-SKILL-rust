# `std::io::PipeReader` struct and `try_clone`

```rust
pub struct PipeReader(/* private fields */);
```

`std::io::PipeReader`. Stable since 1.87.0.

Read end of an anonymous pipe.

## `try_clone`

```rust
pub fn try_clone(&self) -> Result<Self>
```

`impl PipeReader`. Stable since 1.87.0.

Creates a new `PipeReader` instance that shares the same underlying file description.

### Examples

The full example is in [pipe-reader-struct-example.rs](../../../assets/std/pipe-reader-struct-example.rs), 44 lines. It is marked `no_run` upstream.

## Trait implementations

```rust
impl Debug for PipeReader
impl Read for &PipeReader
impl Read for PipeReader
impl AsHandle for PipeReader
impl From<PipeReader> for OwnedHandle
impl From<OwnedHandle> for PipeReader
impl AsRawHandle for PipeReader
impl FromRawHandle for PipeReader
impl IntoRawHandle for PipeReader
impl AsRawFd for PipeReader
impl FromRawFd for PipeReader
impl IntoRawFd for PipeReader
impl AsFd for PipeReader
impl From<PipeReader> for OwnedFd
impl From<OwnedFd> for PipeReader
impl From<PipeReader> for Stdio
```

Source: [`pipe.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/io/pipe.rs#L90).
