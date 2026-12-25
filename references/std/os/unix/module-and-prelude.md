# `std::os::unix` module and its `prelude`

## `std::os::unix` module

Module `std::os::unix`. Stable since 1.0.0. Available with `cfg(unix)`.

Platform-specific extensions to `std` for Unix platforms.

Provides access to platform-level information on Unix platforms, and
exposes Unix-specific functions that would otherwise be inappropriate as
part of the core `std` library.

It exposes more ways to deal with platform-specific strings ([`OsStr`](../../ffi/os-str/os-str-struct/os-str-struct.md),
[`OsString`](../../ffi/os-str/os-string-struct/os-string-struct.md)), allows to set permissions more granularly, extract low-level
file descriptors from files and sockets, and has platform-specific helpers
for spawning processes.

### Examples

```rust,ignore
use std::fs::File;
use std::os::unix::prelude::*;

fn main() -> std::io::Result<()> {
    let f = File::create("foo.txt")?;
    let fd = f.as_raw_fd();

    // use fd with native unix bindings

    Ok(())
}
```

## `std::os::unix::prelude` module

Module `std::os::unix::prelude`. Stable since 1.0.0.

A prelude for conveniently writing platform-specific code.

Includes all extension traits, and some important type definitions.

Source: [`unix`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/mod.rs).
