# `std::task::RawWakerVTable` struct

`std::task::RawWakerVTable`, also `core::task::RawWakerVTable`.

```rust
pub struct RawWakerVTable { /* private fields */ }
```

Stable since 1.36.0.

A virtual function pointer table (vtable) that specifies the behavior
of a [`RawWaker`](raw-waker-struct.md).

The pointer passed to all functions inside the vtable is the `data` pointer
from the enclosing [`RawWaker`](raw-waker-struct.md) object.

The functions inside this struct are only intended to be called on the `data`
pointer of a properly constructed [`RawWaker`](raw-waker-struct.md) object from inside the
[`RawWaker`](raw-waker-struct.md) implementation. Calling one of the contained functions using
any other `data` pointer will cause undefined behavior.

Note that while this type implements `PartialEq`, comparing function pointers, and hence
comparing structs like this that contain function pointers, is unreliable: pointers to the same
function can compare inequal (because functions are duplicated in multiple codegen units), and
pointers to *different* functions can compare equal (since identical functions can be
deduplicated within a codegen unit).

## Thread safety

If the [`RawWaker`](raw-waker-struct.md) will be used to construct a [`Waker`](waker-struct/waker-struct.md) then
these functions must all be thread-safe (even though [`RawWaker`](raw-waker-struct.md) is
[`!Send + !Sync`](../marker/send-trait.md)). This is because [`Waker`](waker-struct/waker-struct.md) is [`Send + Sync`](../marker/send-trait.md),
and it may be moved to arbitrary threads or invoked by `&` reference. For example,
this means that if the `clone` and `drop` functions manage a reference count,
they must do so atomically.

However, if the [`RawWaker`](raw-waker-struct.md) will be used to construct a [`LocalWaker`](local-waker-struct/local-waker-struct.md) instead, then
these functions don't need to be thread safe. This means that [`!Send + !Sync`](../marker/send-trait.md)
 data can be stored in the data pointer, and reference counting does not need any atomic
synchronization. This is because [`LocalWaker`](local-waker-struct/local-waker-struct.md) is not thread safe itself, so it cannot
be sent across threads.

## Trait implementations

```rust
impl StructuralPartialEq for RawWakerVTable
impl PartialEq for RawWakerVTable
impl Copy for RawWakerVTable
impl Clone for RawWakerVTable
impl Debug for RawWakerVTable
```

Source: [`wake.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/task/wake.rs#L109).
