# `std::os::windows::io::FromRawHandle` trait

```rust
pub trait FromRawHandle
```

`std::os::windows::io::FromRawHandle`. Stable since 1.1.0.

Constructs I/O objects from raw handles.

## `from_raw_handle`

```rust
unsafe fn from_raw_handle(handle: RawHandle) -> Self
```

Required. Stable since 1.1.0.

Constructs a new I/O object from the specified raw handle.

This function is typically used to **consume ownership** of the handle
given, passing responsibility for closing the handle to the returned
object. When used in this way, the returned object
will take responsibility for closing it when the object goes out of
scope.

However, consuming ownership is not strictly required. Use a
`From<OwnedHandle>::from` implementation for an API which strictly
consumes ownership.

### Safety

The `handle` passed in must:

  - be an [owned handle](../../../io/io-safety.md#io-safety); in particular, it must be open.
  - be a handle for a resource that may be freed via [`CloseHandle`](https://docs.microsoft.com/en-us/windows/win32/api/handleapi/nf-handleapi-closehandle)
    (as opposed to `RegCloseKey` or other close functions).

Note that the handle *may* have the value `INVALID_HANDLE_VALUE` (-1),
which is sometimes a valid handle value. See [here](https://devblogs.microsoft.com/oldnewthing/20040302-00/?p=40443) for the full story.

Source: [`raw.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/io/raw.rs#L45).
