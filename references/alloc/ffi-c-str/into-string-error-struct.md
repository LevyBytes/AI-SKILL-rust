# `std::ffi::c_str::IntoStringError` struct

```rust
pub struct IntoStringError { /* private fields */ }
```

`std::ffi::c_str::IntoStringError`, also `std::ffi::IntoStringError`, `alloc::ffi::c_str::IntoStringError`, `alloc::ffi::IntoStringError`. Stable since 1.64.0.

An error indicating invalid UTF-8 when converting a [`CString`](cstring-struct/cstring-struct.md) into a [`String`](../string/string-struct/string-struct.md).

`CString` is just a wrapper over a buffer of bytes with a nul terminator;
[`CString::into_string`](cstring-struct/into-string-and-try-from.md#into_string) performs UTF-8 validation on those bytes and may
return this error.

This `struct` is created by [`CString::into_string()`](cstring-struct/into-string-and-try-from.md#into_string). See
its documentation for more.

## `into_cstring`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub fn into_cstring(self) -> CString
```

`impl IntoStringError`. Stable since 1.7.0.

Consumes this error, returning original [`CString`](cstring-struct/cstring-struct.md) which generated the
error.

## `utf8_error`

```rust
#[must_use]
pub fn utf8_error(&self) -> Utf8Error
```

`impl IntoStringError`. Stable since 1.7.0.

Access the underlying UTF-8 error that was the cause of this error.

## Trait implementations

```rust
impl Clone for IntoStringError
impl StructuralPartialEq for IntoStringError
impl PartialEq for IntoStringError
impl Eq for IntoStringError
impl Debug for IntoStringError
impl Display for IntoStringError
impl Error for IntoStringError
```

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/ffi/c_str.rs#L224).
