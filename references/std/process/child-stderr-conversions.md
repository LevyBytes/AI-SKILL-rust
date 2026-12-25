# `ChildStderr`: conversions with `Stdio`, `OwnedFd` and `OwnedHandle`

## `From<ChildStderr>` for `OwnedFd`

```rust
impl From<ChildStderr> for OwnedFd {
    fn from(child_stderr: ChildStderr) -> OwnedFd;
}
```

Stable since 1.63.0. Available with `cfg(unix)`.

Takes ownership of a [`ChildStderr`](child-stderr-struct.md)'s file descriptor.

## `From<OwnedFd>` for `ChildStderr`

```rust
impl From<OwnedFd> for ChildStderr
```

Stable since 1.74.0. Available with `cfg(unix)`.

Creates a `ChildStderr` from the provided `OwnedFd`.

The provided file descriptor must point to a pipe
with the `CLOEXEC` flag set.

## `From<ChildStderr>` for `OwnedHandle`

```rust
impl From<ChildStderr> for OwnedHandle {
    fn from(child_stderr: ChildStderr) -> OwnedHandle;
}
```

Stable since 1.63.0. Available with `cfg(windows)`.

Takes ownership of a [`ChildStderr`](child-stderr-struct.md)'s file handle.

## `From<OwnedHandle>` for `ChildStderr`

```rust
impl From<OwnedHandle> for ChildStderr
```

Stable since 1.74.0. Available with `cfg(windows)`.

Creates a `ChildStderr` from the provided `OwnedHandle`.

The provided handle must be asynchronous, as reading and
writing from and to it is implemented using asynchronous APIs.

## `From<ChildStderr>` for `Stdio`

```rust
impl From<ChildStderr> for Stdio {
    fn from(child: ChildStderr) -> Stdio;
}
```

Stable since 1.20.0.

Converts a [`ChildStderr`](child-stderr-struct.md) into a [`Stdio`](stdio-struct/stdio-struct.md).

### Examples

```rust,no_run
use std::process::{Command, Stdio};

let reverse = Command::new("rev")
    .arg("non_existing_file.txt")
    .stderr(Stdio::piped())
    .spawn()
    .expect("rev command should start");

let cat = Command::new("cat")
    .arg("-")
    .stdin(reverse.stderr.unwrap()) // Converted into a Stdio here
    .output()
    .expect("cat command should execute successfully");

assert_eq!(
    String::from_utf8_lossy(&cat.stdout),
    "rev: cannot open non_existing_file.txt: No such file or directory\n"
);
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/process.rs#L728), [`handle.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/io/handle.rs), [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/process.rs) and 1 more files.
