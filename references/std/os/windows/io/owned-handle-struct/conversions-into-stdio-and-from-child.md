# `OwnedHandle`: conversions into `Stdio` and the child pipe types, and from `Child`

## `From<OwnedHandle>` for `Stdio`

```rust
impl From<OwnedHandle> for Stdio {
    fn from(handle: OwnedHandle) -> Stdio;
}
```

Stable since 1.63.0. Available with `cfg(windows)`.

Takes ownership of a handle and returns a [`Stdio`](../../../../process/stdio-struct/stdio-struct.md)
that can attach a stream to it.

## `From<Child>` for `OwnedHandle`

```rust
impl From<Child> for OwnedHandle {
    fn from(child: Child) -> OwnedHandle;
}
```

Stable since 1.63.0. Available with `cfg(windows)`.

Takes ownership of a [`Child`](../../../../process/child-struct/child-struct.md)'s process handle.

## `From<OwnedHandle>` for `ChildStdin`

```rust
impl From<OwnedHandle> for ChildStdin
```

Stable since 1.74.0. Available with `cfg(windows)`.

Creates a `ChildStdin` from the provided `OwnedHandle`.

The provided handle must be asynchronous, as reading and
writing from and to it is implemented using asynchronous APIs.

## `From<OwnedHandle>` for `ChildStdout`

```rust
impl From<OwnedHandle> for ChildStdout
```

Stable since 1.74.0. Available with `cfg(windows)`.

Creates a `ChildStdout` from the provided `OwnedHandle`.

The provided handle must be asynchronous, as reading and
writing from and to it is implemented using asynchronous APIs.

## `From<OwnedHandle>` for `ChildStderr`

```rust
impl From<OwnedHandle> for ChildStderr
```

Stable since 1.74.0. Available with `cfg(windows)`.

Creates a `ChildStderr` from the provided `OwnedHandle`.

The provided handle must be asynchronous, as reading and
writing from and to it is implemented using asynchronous APIs.

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/process.rs#L25).
