# `std::os::windows::io`: `HandleOrNull` and `NullHandleError`

## `HandleOrNull` struct

```rust
#[repr(transparent)]
pub struct HandleOrNull(/* private fields */);
```

`std::os::windows::io::HandleOrNull`. Stable since 1.63.0.

FFI type for handles in return values or out parameters, where `NULL` is used
as a sentry value to indicate errors, such as in the return value of `CreateThread`. This uses
`repr(transparent)` and has the representation of a host handle, so that it can be used in such
FFI declarations.

The only thing you can usefully do with a `HandleOrNull` is to convert it into an
`OwnedHandle` using its [`TryFrom`](../../../../core/convert/try-from-trait.md) implementation; this conversion takes care of the check for
`NULL`. This ensures that such FFI calls cannot start using the handle without
checking for `NULL` first.

This type may hold any handle value that [`OwnedHandle`](owned-handle-struct/owned-handle-struct.md) may hold. As with `OwnedHandle`, when
it holds `-1`, that value is interpreted as a valid handle value, such as
[the current process handle](https://docs.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-getcurrentprocess#remarks), and not `INVALID_HANDLE_VALUE`.

If this holds a non-null handle, it will close the handle on drop.

### `from_raw_handle`

```rust
pub unsafe fn from_raw_handle(handle: RawHandle) -> Self
```

`impl HandleOrNull`. Stable since 1.63.0.

Constructs a new instance of `Self` from the given `RawHandle` returned
from a Windows API that uses null to indicate failure, such as
`CreateThread`.

Use `HandleOrInvalid` instead of `HandleOrNull` for APIs that
use `INVALID_HANDLE_VALUE` to indicate failure.

#### Safety

The passed `handle` value must either satisfy the safety requirements
of [`FromRawHandle::from_raw_handle`](from-raw-handle-trait.md#from_raw_handle), or be null. Note that not all
Windows APIs use null for errors; see [here](https://devblogs.microsoft.com/oldnewthing/20040302-00/?p=40443) for the full story.

### Trait implementations

```rust
impl Debug for HandleOrNull
impl Send for HandleOrNull
impl Sync for HandleOrNull
impl TryFrom<HandleOrNull> for OwnedHandle
impl Drop for HandleOrNull
```

## `NullHandleError` struct

```rust
pub struct NullHandleError(/* private fields */);
```

`std::os::windows::io::NullHandleError`. Stable since 1.63.0.

This is the error type used by `HandleOrNull` when attempting to convert
into a handle, to indicate that the value is null.

### Trait implementations

```rust
impl Debug for NullHandleError
impl Clone for NullHandleError
impl StructuralPartialEq for NullHandleError
impl PartialEq for NullHandleError
impl Eq for NullHandleError
impl Display for NullHandleError
impl Error for NullHandleError
```

Source: [`handle.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/io/handle.rs#L90).
