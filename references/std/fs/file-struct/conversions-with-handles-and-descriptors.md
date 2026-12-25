# `File`: conversions with `OwnedHandle`, `OwnedFd` and `Stdio`

## `From<File>` for `OwnedHandle`

```rust
impl From<File> for OwnedHandle {
    fn from(file: File) -> OwnedHandle;
}
```

Stable since 1.63.0. Available with `cfg(windows)`.

Takes ownership of a [`File`](file-struct.md)'s underlying file handle.

## `From<OwnedHandle>` for `File`

```rust
impl From<OwnedHandle> for File {
    fn from(owned: OwnedHandle) -> Self;
}
```

Stable since 1.63.0. Available with `cfg(windows)`.

Returns a [`File`](file-struct.md) that takes ownership of the given handle.

## `From<File>` for `OwnedFd`

```rust
impl From<File> for OwnedFd {
    fn from(file: File) -> OwnedFd;
}
```

Stable since 1.63.0.

Takes ownership of a [`File`](file-struct.md)'s underlying file descriptor.

## `From<OwnedFd>` for `File`

```rust
impl From<OwnedFd> for File {
    fn from(owned_fd: OwnedFd) -> Self;
}
```

Stable since 1.63.0.

Returns a [`File`](file-struct.md) that takes ownership of the given
file descriptor.

## `From<File>` for `Stdio`

```rust
impl From<File> for Stdio {
    fn from(file: File) -> Stdio;
}
```

Stable since 1.20.0.

Converts a [`File`](file-struct.md) into a [`Stdio`](../../process/stdio-struct/stdio-struct.md).

### Examples

`File` will be converted to `Stdio` using `Stdio::from` under the hood.

```rust,no_run
use std::fs::File;
use std::process::Command;

// With the `foo.txt` file containing "Hello, world!"
let file = File::open("foo.txt")?;

let reverse = Command::new("rev")
    .stdin(file)  // Implicit File conversion into a Stdio
    .output()?;

assert_eq!(reverse.stdout, b"!dlrow ,olleH");
# std::io::Result::Ok(())
```

Source: [`handle.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/io/handle.rs#L530), [`owned.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/fd/owned.rs), [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs).
