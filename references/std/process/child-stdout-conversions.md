# `ChildStdout`: conversions with `Stdio`, `OwnedFd` and `OwnedHandle`

## `From<ChildStdout>` for `OwnedFd`

```rust
impl From<ChildStdout> for OwnedFd {
    fn from(child_stdout: ChildStdout) -> OwnedFd;
}
```

Stable since 1.63.0. Available with `cfg(unix)`.

Takes ownership of a [`ChildStdout`](child-stdout-struct.md)'s file descriptor.

## `From<OwnedFd>` for `ChildStdout`

```rust
impl From<OwnedFd> for ChildStdout
```

Stable since 1.74.0. Available with `cfg(unix)`.

Creates a `ChildStdout` from the provided `OwnedFd`.

The provided file descriptor must point to a pipe
with the `CLOEXEC` flag set.

## `From<ChildStdout>` for `OwnedHandle`

```rust
impl From<ChildStdout> for OwnedHandle {
    fn from(child_stdout: ChildStdout) -> OwnedHandle;
}
```

Stable since 1.63.0. Available with `cfg(windows)`.

Takes ownership of a [`ChildStdout`](child-stdout-struct.md)'s file handle.

## `From<OwnedHandle>` for `ChildStdout`

```rust
impl From<OwnedHandle> for ChildStdout
```

Stable since 1.74.0. Available with `cfg(windows)`.

Creates a `ChildStdout` from the provided `OwnedHandle`.

The provided handle must be asynchronous, as reading and
writing from and to it is implemented using asynchronous APIs.

## `From<ChildStdout>` for `Stdio`

```rust
impl From<ChildStdout> for Stdio {
    fn from(child: ChildStdout) -> Stdio;
}
```

Stable since 1.20.0.

Converts a [`ChildStdout`](child-stdout-struct.md) into a [`Stdio`](stdio-struct/stdio-struct.md).

### Examples

`ChildStdout` will be converted to `Stdio` using `Stdio::from` under the hood.

```rust,no_run
use std::process::{Command, Stdio};

let hello = Command::new("echo")
    .arg("Hello, world!")
    .stdout(Stdio::piped())
    .spawn()
    .expect("echo command should start");

let reverse = Command::new("rev")
    .stdin(hello.stdout.unwrap())  // Converted into a Stdio here
    .output()
    .expect("rev command should execute successfully");

assert_eq!(reverse.stdout, b"!dlrow ,olleH\n");
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/process.rs#L698), [`handle.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/io/handle.rs), [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/process.rs) and 1 more files.
