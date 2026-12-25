# `OwnedHandle`: conversions with `File`, and from `ChildStdin`, `ChildStdout` and `ChildStderr`

## `From<File>` for `OwnedHandle`

```rust
impl From<File> for OwnedHandle {
    fn from(file: File) -> OwnedHandle;
}
```

Stable since 1.63.0. Available with `cfg(windows)`.

Takes ownership of a [`File`](../../../../fs/file-struct/file-struct.md)'s underlying file handle.

## `From<OwnedHandle>` for `File`

```rust
impl From<OwnedHandle> for File {
    fn from(owned: OwnedHandle) -> Self;
}
```

Stable since 1.63.0. Available with `cfg(windows)`.

Returns a [`File`](../../../../fs/file-struct/file-struct.md) that takes ownership of the given handle.

## `From<ChildStdin>` for `OwnedHandle`

```rust
impl From<ChildStdin> for OwnedHandle {
    fn from(child_stdin: ChildStdin) -> OwnedHandle;
}
```

Stable since 1.63.0. Available with `cfg(windows)`.

Takes ownership of a [`ChildStdin`](../../../../process/child-stdin-struct.md)'s file handle.

## `From<ChildStdout>` for `OwnedHandle`

```rust
impl From<ChildStdout> for OwnedHandle {
    fn from(child_stdout: ChildStdout) -> OwnedHandle;
}
```

Stable since 1.63.0. Available with `cfg(windows)`.

Takes ownership of a [`ChildStdout`](../../../../process/child-stdout-struct.md)'s file handle.

## `From<ChildStderr>` for `OwnedHandle`

```rust
impl From<ChildStderr> for OwnedHandle {
    fn from(child_stderr: ChildStderr) -> OwnedHandle;
}
```

Stable since 1.63.0. Available with `cfg(windows)`.

Takes ownership of a [`ChildStderr`](../../../../process/child-stderr-struct.md)'s file handle.

Source: [`handle.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/io/handle.rs#L530).
