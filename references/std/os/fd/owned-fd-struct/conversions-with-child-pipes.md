# `OwnedFd`: conversions with `ChildStdin`, `ChildStdout` and `ChildStderr`

## `From<OwnedFd>` for `ChildStdin`

```rust
impl From<OwnedFd> for ChildStdin
```

Stable since 1.74.0. Available with `cfg(unix)`.

Creates a `ChildStdin` from the provided `OwnedFd`.

The provided file descriptor must point to a pipe
with the `CLOEXEC` flag set.

## `From<ChildStdout>` for `OwnedFd`

```rust
impl From<ChildStdout> for OwnedFd {
    fn from(child_stdout: ChildStdout) -> OwnedFd;
}
```

Stable since 1.63.0. Available with `cfg(unix)`.

Takes ownership of a [`ChildStdout`](../../../process/child-stdout-struct.md)'s file descriptor.

## `From<OwnedFd>` for `ChildStdout`

```rust
impl From<OwnedFd> for ChildStdout
```

Stable since 1.74.0. Available with `cfg(unix)`.

Creates a `ChildStdout` from the provided `OwnedFd`.

The provided file descriptor must point to a pipe
with the `CLOEXEC` flag set.

## `From<ChildStderr>` for `OwnedFd`

```rust
impl From<ChildStderr> for OwnedFd {
    fn from(child_stderr: ChildStderr) -> OwnedFd;
}
```

Stable since 1.63.0. Available with `cfg(unix)`.

Takes ownership of a [`ChildStderr`](../../../process/child-stderr-struct.md)'s file descriptor.

## `From<OwnedFd>` for `ChildStderr`

```rust
impl From<OwnedFd> for ChildStderr
```

Stable since 1.74.0. Available with `cfg(unix)`.

Creates a `ChildStderr` from the provided `OwnedFd`.

The provided file descriptor must point to a pipe
with the `CLOEXEC` flag set.

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/process.rs#L681).
