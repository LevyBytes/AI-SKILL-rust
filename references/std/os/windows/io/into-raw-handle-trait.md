# `std::os::windows::io::IntoRawHandle` trait

```rust
pub trait IntoRawHandle
```

`std::os::windows::io::IntoRawHandle`. Stable since 1.4.0.

A trait to express the ability to consume an object and acquire ownership of
its raw `HANDLE`.

## `into_raw_handle`

```rust
#[must_use = "losing the raw handle may leak resources"]
fn into_raw_handle(self) -> RawHandle
```

Required. Stable since 1.4.0.

Consumes this object, returning the raw underlying handle.

This function is typically used to **transfer ownership** of the underlying
handle to the caller. When used in this way, callers are then the unique
owners of the handle and must close it once it's no longer needed.

However, transferring ownership is not strictly required. Use a
`Into<OwnedHandle>::into` implementation for an API which strictly
transfers ownership.

Source: [`raw.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/io/raw.rs#L78).
