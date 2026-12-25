# `std::os::windows::io`: `HandleOrInvalid` and `InvalidHandleError`

## `HandleOrInvalid` struct

```rust
#[repr(transparent)]
pub struct HandleOrInvalid(/* private fields */);
```

`std::os::windows::io::HandleOrInvalid`. Stable since 1.63.0.

FFI type for handles in return values or out parameters, where `INVALID_HANDLE_VALUE` is used
as a sentry value to indicate errors, such as in the return value of `CreateFileW`. This uses
`repr(transparent)` and has the representation of a host handle, so that it can be used in such
FFI declarations.

The only thing you can usefully do with a `HandleOrInvalid` is to convert it into an
`OwnedHandle` using its [`TryFrom`](../../../../core/convert/try-from-trait.md) implementation; this conversion takes care of the check for
`INVALID_HANDLE_VALUE`. This ensures that such FFI calls cannot start using the handle without
checking for `INVALID_HANDLE_VALUE` first.

This type may hold any handle value that [`OwnedHandle`](owned-handle-struct/owned-handle-struct.md) may hold, except that when it holds
`-1`, that value is interpreted to mean `INVALID_HANDLE_VALUE`.

If holds a handle other than `INVALID_HANDLE_VALUE`, it will close the handle on drop.

### `from_raw_handle`

```rust
pub unsafe fn from_raw_handle(handle: RawHandle) -> Self
```

`impl HandleOrInvalid`. Stable since 1.63.0.

Constructs a new instance of `Self` from the given `RawHandle` returned
from a Windows API that uses `INVALID_HANDLE_VALUE` to indicate
failure, such as `CreateFileW`.

Use `HandleOrNull` instead of `HandleOrInvalid` for APIs that
use null to indicate failure.

#### Safety

The passed `handle` value must either satisfy the safety requirements
of [`FromRawHandle::from_raw_handle`](from-raw-handle-trait.md#from_raw_handle), or be
`INVALID_HANDLE_VALUE` (-1). Note that not all Windows APIs use
`INVALID_HANDLE_VALUE` for errors; see [here](https://devblogs.microsoft.com/oldnewthing/20040302-00/?p=40443) for the full story.

### Trait implementations

```rust
impl Debug for HandleOrInvalid
impl Send for HandleOrInvalid
impl Sync for HandleOrInvalid
impl TryFrom<HandleOrInvalid> for OwnedHandle
impl Drop for HandleOrInvalid
```

## `InvalidHandleError` struct

```rust
pub struct InvalidHandleError(/* private fields */);
```

`std::os::windows::io::InvalidHandleError`. Stable since 1.63.0.

This is the error type used by `HandleOrInvalid` when attempting to
convert into a handle, to indicate that the value is
`INVALID_HANDLE_VALUE`.

### Trait implementations

```rust
impl Debug for InvalidHandleError
impl Clone for InvalidHandleError
impl StructuralPartialEq for InvalidHandleError
impl PartialEq for InvalidHandleError
impl Eq for InvalidHandleError
impl Display for InvalidHandleError
impl Error for InvalidHandleError
```

Source: [`handle.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/io/handle.rs#L109).
