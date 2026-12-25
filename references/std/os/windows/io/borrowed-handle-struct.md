# `std::os::windows::io::BorrowedHandle` struct

```rust
#[repr(transparent)]
pub struct BorrowedHandle<'handle> { /* private fields */ }
```

`std::os::windows::io::BorrowedHandle`. Stable since 1.63.0.

A borrowed handle.

This has a lifetime parameter to tie it to the lifetime of something that
owns the handle.

This uses `repr(transparent)` and has the representation of a host handle,
so it can be used in FFI in places where a handle is passed as an argument,
it is not captured or consumed.

Note that it *may* have the value `-1`, which in `BorrowedHandle` always
represents a valid handle value, such as [the current process handle](https://docs.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-getcurrentprocess#remarks), and
not `INVALID_HANDLE_VALUE`, despite the two having the same value. See
[here](https://devblogs.microsoft.com/oldnewthing/20040302-00/?p=40443) for the full story.

And, it *may* have the value `NULL` (0), which can occur when consoles are
detached from processes, or when `windows_subsystem` is used.

This type's `.to_owned()` implementation returns another `BorrowedHandle`
rather than an `OwnedHandle`. It just makes a trivial copy of the raw
handle, which is then borrowed under the same lifetime.

## `borrow_raw`

```rust
pub const unsafe fn borrow_raw(handle: RawHandle) -> Self
```

`impl BorrowedHandle<'_>`. Stable since 1.63.0; const since 1.63.0.

Returns a `BorrowedHandle` holding the given raw handle.

### Safety

The resource pointed to by `handle` must be a valid open handle, it
must remain open for the duration of the returned `BorrowedHandle`.

Note that it *may* have the value `INVALID_HANDLE_VALUE` (-1), which is
sometimes a valid handle value. See [here](https://devblogs.microsoft.com/oldnewthing/20040302-00/?p=40443) for the full story.

And, it *may* have the value `NULL` (0), which can occur when consoles are
detached from processes, or when `windows_subsystem` is used.

## `try_clone_to_owned`

```rust
pub fn try_clone_to_owned(&self) -> Result<OwnedHandle>
```

`impl BorrowedHandle<'_>`. Stable since 1.63.0.

Creates a new `OwnedHandle` instance that shares the same underlying
object as the existing `BorrowedHandle` instance.

## Trait implementations

```rust
impl<'handle> Copy for BorrowedHandle<'handle>
impl<'handle> Clone for BorrowedHandle<'handle>
impl Send for BorrowedHandle<'_>
impl Sync for BorrowedHandle<'_>
impl AsRawHandle for BorrowedHandle<'_>
impl Debug for BorrowedHandle<'_>
impl IsTerminal for BorrowedHandle<'_>
impl AsHandle for BorrowedHandle<'_>
```

Source: [`handle.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/io/handle.rs#L38).
