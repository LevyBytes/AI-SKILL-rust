# Traits implemented by `OwnedHandle`

## Operator traits

```rust
impl Drop for OwnedHandle
```

## Conversion traits

```rust
impl TryFrom<HandleOrNull> for OwnedHandle
impl TryFrom<HandleOrInvalid> for OwnedHandle
impl From<File> for OwnedHandle
impl From<OwnedHandle> for File
impl From<ChildStdin> for OwnedHandle
impl From<ChildStdout> for OwnedHandle
impl From<ChildStderr> for OwnedHandle
impl<T> From<JoinHandle<T>> for OwnedHandle
impl From<PipeReader> for OwnedHandle
impl From<PipeWriter> for OwnedHandle
impl From<OwnedHandle> for PipeReader
impl From<OwnedHandle> for PipeWriter
impl From<OwnedHandle> for Stdio
impl From<Child> for OwnedHandle
impl From<OwnedHandle> for ChildStdin
impl From<OwnedHandle> for ChildStdout
impl From<OwnedHandle> for ChildStderr
impl From<Dir> for OwnedHandle
impl From<OwnedHandle> for Dir
```

## Comparison, cloning, hashing and marker traits

```rust
impl Send for OwnedHandle
impl Sync for OwnedHandle
```

## Formatting and error traits

```rust
impl Debug for OwnedHandle
```

## Other traits

```rust
impl AsRawHandle for OwnedHandle
impl IntoRawHandle for OwnedHandle
impl FromRawHandle for OwnedHandle
impl IsTerminal for OwnedHandle
impl AsHandle for OwnedHandle
```

Source: [`handle.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/io/handle.rs#L66).
