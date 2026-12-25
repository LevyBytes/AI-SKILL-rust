# Traits implemented by `File`

## Conversion traits

```rust
impl From<File> for OwnedHandle
impl From<OwnedHandle> for File
impl From<File> for OwnedFd
impl From<OwnedFd> for File
impl From<File> for Stdio
```

## Formatting and error traits

```rust
impl Debug for File
```

## Other traits

```rust
impl Read for &File
impl Write for &File
impl Seek for &File
impl Read for File
impl Write for File
impl Seek for File
impl IsTerminal for File
impl FileExt for File
impl AsHandle for File
impl AsRawHandle for File
impl FromRawHandle for File
impl IntoRawHandle for File
impl AsRawFd for File
impl FromRawFd for File
impl IntoRawFd for File
impl AsFd for File
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L135).
