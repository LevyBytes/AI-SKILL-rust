# `std::os::windows::io::AsRawHandle` trait and the `RawHandle` type alias

## `AsRawHandle` trait

```rust
pub trait AsRawHandle
```

`std::os::windows::io::AsRawHandle`. Stable since 1.0.0.

Extracts raw handles.

### `as_raw_handle`

```rust
fn as_raw_handle(&self) -> RawHandle
```

Required. Stable since 1.0.0.

Extracts the raw handle.

This function is typically used to **borrow** an owned handle.
When used in this way, this method does **not** pass ownership of the
raw handle to the caller, and the handle is only guaranteed
to be valid while the original object has not yet been destroyed.

This function may return null, such as when called on [`Stdin`](../../../io/stdin-struct/stdin-struct.md),
[`Stdout`](../../../io/stdout-struct/stdout-struct.md), or [`Stderr`](../../../io/stderr-struct/stderr-struct.md) when the console is detached.

However, borrowing is not strictly required. See [`AsHandle::as_handle`](as-handle-trait.md#as_handle)
for an API which strictly borrows a handle.

## `RawHandle` type alias

```rust
pub type RawHandle = HANDLE;
```

`std::os::windows::io::RawHandle`. Stable since 1.0.0.

Raw HANDLEs.

Source: [`raw.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/io/raw.rs#L22).
