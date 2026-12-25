# `std::os::wasi` module, its `prelude` and `io`

## `std::os::wasi` module

Module `std::os::wasi`. Stable since 1.0.0. Available with `cfg(target_os = "wasi")`.

Platform-specific extensions to `std` for the WebAssembly System Interface (WASI).

Provides access to platform-level information on WASI, and exposes
WASI-specific functions that would otherwise be inappropriate as
part of the core `std` library.

It exposes more ways to deal with platform-specific strings (`OsStr`,
`OsString`), allows to set permissions more granularly, extract low-level
file descriptors from files and sockets, and has platform-specific helpers
for spawning processes.

### Examples

```rust,ignore
use std::fs::File;
use std::os::wasi::prelude::*;

fn main() -> std::io::Result<()> {
    let f = File::create("foo.txt")?;
    let fd = f.as_raw_fd();

    // use fd with native WASI bindings

    Ok(())
}
```

## `std::os::wasi::prelude` module

Module `std::os::wasi::prelude`. Stable since 1.0.0.

A prelude for conveniently writing platform-specific code.

Includes all extension traits, and some important type definitions.

## `std::os::wasi::io` module

Module `std::os::wasi::io`. Stable since 1.65.0.

WASI-specific extensions to general I/O primitives.

Source: [`wasi`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/wasi/mod.rs), [`io`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/wasi/io/mod.rs).
