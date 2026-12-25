# `ChildStdin`: conversions with `Stdio`, `OwnedFd` and `OwnedHandle`

## `From<ChildStdin>` for `OwnedFd`

```rust
impl From<ChildStdin> for OwnedFd {
    fn from(child_stdin: ChildStdin) -> OwnedFd;
}
```

Stable since 1.63.0. Available with `cfg(unix)`.

Takes ownership of a [`ChildStdin`](child-stdin-struct.md)'s file descriptor.

## `From<OwnedFd>` for `ChildStdin`

```rust
impl From<OwnedFd> for ChildStdin
```

Stable since 1.74.0. Available with `cfg(unix)`.

Creates a `ChildStdin` from the provided `OwnedFd`.

The provided file descriptor must point to a pipe
with the `CLOEXEC` flag set.

## `From<ChildStdin>` for `OwnedHandle`

```rust
impl From<ChildStdin> for OwnedHandle {
    fn from(child_stdin: ChildStdin) -> OwnedHandle;
}
```

Stable since 1.63.0. Available with `cfg(windows)`.

Takes ownership of a [`ChildStdin`](child-stdin-struct.md)'s file handle.

## `From<OwnedHandle>` for `ChildStdin`

```rust
impl From<OwnedHandle> for ChildStdin
```

Stable since 1.74.0. Available with `cfg(windows)`.

Creates a `ChildStdin` from the provided `OwnedHandle`.

The provided handle must be asynchronous, as reading and
writing from and to it is implemented using asynchronous APIs.

## `From<ChildStdin>` for `Stdio`

```rust
impl From<ChildStdin> for Stdio {
    fn from(child: ChildStdin) -> Stdio;
}
```

Stable since 1.20.0.

Converts a [`ChildStdin`](child-stdin-struct.md) into a [`Stdio`](stdio-struct/stdio-struct.md).

### Examples

`ChildStdin` will be converted to `Stdio` using `Stdio::from` under the hood.

```rust,no_run
use std::process::{Command, Stdio};

let reverse = Command::new("rev")
    .stdin(Stdio::piped())
    .spawn()
    .expect("rev command should start");

let _echo = Command::new("echo")
    .arg("Hello, world!")
    .stdout(reverse.stdin.unwrap()) // Converted into a Stdio here
    .output()
    .expect("echo command should execute successfully");

// "!dlrow ,olleH" echoed to console
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/process.rs#L668), [`handle.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/io/handle.rs), [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/process.rs) and 1 more files.
