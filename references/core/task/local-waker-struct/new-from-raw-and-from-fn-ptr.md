# `LocalWaker`: creating with `new`, `from_raw` and `from_fn_ptr`

## `new`

```rust
#[must_use]
pub const unsafe fn new(data: *const (), vtable: &'static RawWakerVTable) -> Self
```

`impl LocalWaker`. Nightly-only: `local_waker`.

Creates a new `LocalWaker` from the provided `data` pointer and `vtable`.

[What the `data` pointer may hold, and who receives it](../raw-waker-struct.md#new).

The `vtable` customizes the behavior of a `LocalWaker`. For each
operation on the `LocalWaker`, the associated function in the `vtable`
will be called.

### Safety

The behavior of the returned `Waker` is undefined if the contract defined
in [`RawWakerVTable`](../raw-waker-vtable-struct.md)'s documentation is not upheld.

## `from_raw`

```rust
#[must_use]
pub const unsafe fn from_raw(waker: RawWaker) -> LocalWaker
```

`impl LocalWaker`. Nightly-only: `local_waker`.

Creates a new `LocalWaker` from [`RawWaker`](../raw-waker-struct.md).

The behavior of the returned `LocalWaker` is undefined if the contract defined
in [`RawWaker`](../raw-waker-struct.md)'s and [`RawWakerVTable`](../raw-waker-vtable-struct.md)'s documentation is not upheld.
Therefore this method is unsafe.

## `from_fn_ptr`

```rust
#[must_use]
pub const fn from_fn_ptr(f: fn()) -> Self
```

`impl LocalWaker`. Nightly-only: `waker_from_fn_ptr`.

Constructs a `LocalWaker` from a function pointer.

Source: [`wake.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/task/wake.rs#L836).
