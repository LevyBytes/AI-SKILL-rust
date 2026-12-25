# `Stdio`: conversions from `ChildStdin`, `ChildStdout`, `OwnedFd` and `OwnedHandle`

## `From<OwnedFd>` for `Stdio`

```rust
impl From<OwnedFd> for Stdio {
    fn from(fd: OwnedFd) -> Stdio;
}
```

Stable since 1.63.0. Available with `cfg(unix)`.

Takes ownership of a file descriptor and returns a [`Stdio`](stdio-struct.md)
that can attach a stream to it.

## `From<OwnedHandle>` for `Stdio`

```rust
impl From<OwnedHandle> for Stdio {
    fn from(handle: OwnedHandle) -> Stdio;
}
```

Stable since 1.63.0. Available with `cfg(windows)`.

Takes ownership of a handle and returns a [`Stdio`](stdio-struct.md)
that can attach a stream to it.

## `From<ChildStdin>` for `Stdio`

```rust
impl From<ChildStdin> for Stdio {
    fn from(child: ChildStdin) -> Stdio;
}
```

Stable since 1.20.0.

Converts a [`ChildStdin`](../child-stdin-struct.md) into a [`Stdio`](stdio-struct.md).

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

## `From<ChildStdout>` for `Stdio`

```rust
impl From<ChildStdout> for Stdio {
    fn from(child: ChildStdout) -> Stdio;
}
```

Stable since 1.20.0.

Converts a [`ChildStdout`](../child-stdout-struct.md) into a [`Stdio`](stdio-struct.md).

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

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/process.rs#L600), [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/process.rs), [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs).
