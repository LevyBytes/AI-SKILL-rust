# `std::os::windows` module, its `prelude` and `thread`

## `std::os::windows` module

Module `std::os::windows`. Stable since 1.0.0. Available with `cfg(windows)`.

Platform-specific extensions to `std` for Windows.

Provides access to platform-level information for Windows, and exposes
Windows-specific idioms that would otherwise be inappropriate as part
the core `std` library. These extensions allow developers to use
`std` types and idioms with Windows in a way that the normal
platform-agnostic idioms would not normally support.

### Examples

```rust,no_run
use std::fs::File;
use std::os::windows::prelude::*;

fn main() -> std::io::Result<()> {
    let f = File::create("foo.txt")?;
    let handle = f.as_raw_handle();

    // use handle with native windows bindings

    Ok(())
}
```

## `std::os::windows::prelude` module

Module `std::os::windows::prelude`. Stable since 1.0.0.

A prelude for conveniently writing platform-specific code.

Includes all extension traits, and some important type definitions.

## `std::os::windows::thread` module

Module `std::os::windows::thread`. Stable since 1.9.0.

Windows-specific extensions to primitives in the [`std::thread`](../../thread/the-threading-model.md) module.

Source: [`windows`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/mod.rs), [`thread.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/thread.rs).
