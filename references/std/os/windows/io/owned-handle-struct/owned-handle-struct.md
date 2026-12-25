# `std::os::windows::io::OwnedHandle` struct and `try_clone`

## `std::os::windows::io::OwnedHandle` struct

```rust
#[repr(transparent)]
pub struct OwnedHandle { /* private fields */ }
```

`std::os::windows::io::OwnedHandle`.

Stable since 1.63.0.

An owned handle.

This closes the handle on drop.

Note that it *may* have the value `-1`, which in `OwnedHandle` always
represents a valid handle value, such as [the current process handle](https://docs.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-getcurrentprocess#remarks), and
not `INVALID_HANDLE_VALUE`, despite the two having the same value. See
[here](https://devblogs.microsoft.com/oldnewthing/20040302-00/?p=40443) for the full story.

And, it *may* have the value `NULL` (0), which can occur when consoles are
detached from processes, or when `windows_subsystem` is used.

`OwnedHandle` uses [`CloseHandle`](https://docs.microsoft.com/en-us/windows/win32/api/handleapi/nf-handleapi-closehandle) to close its handle on drop. As such,
it must not be used with handles to open registry keys which need to be
closed with [`RegCloseKey`](https://docs.microsoft.com/en-us/windows/win32/api/winreg/nf-winreg-regclosekey) instead.

## `try_clone`

```rust
pub fn try_clone(&self) -> Result<Self>
```

`impl OwnedHandle`. Stable since 1.63.0.

Creates a new `OwnedHandle` instance that shares the same underlying
object as the existing `OwnedHandle` instance.

Source: [`handle.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/io/handle.rs#L66).
