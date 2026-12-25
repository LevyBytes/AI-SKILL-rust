# `Waker`: creating with `new`, `from_raw` and `from_fn_ptr`

## `new`

```rust
#[must_use]
pub const unsafe fn new(data: *const (), vtable: &'static RawWakerVTable) -> Self
```

`impl Waker`. Stable since 1.83.0; const since 1.83.0.

Creates a new `Waker` from the provided `data` pointer and `vtable`.

[What the `data` pointer may hold, and who receives it](../raw-waker-struct.md#new).

It is important to consider that the `data` pointer must point to a
thread safe type such as an `Arc`.

The `vtable` customizes the behavior of a `Waker`. For each operation
on the `Waker`, the associated function in the `vtable` will be called.

### Safety

The behavior of the returned `Waker` is undefined if the contract defined
in [`RawWakerVTable`](../raw-waker-vtable-struct.md)'s documentation is not upheld.

(Authors wishing to avoid unsafe code may implement the [`Wake`](../../../alloc/task/wake-trait.md) trait instead, at the
cost of a required heap allocation.)

## `from_raw`

```rust
#[must_use]
pub const unsafe fn from_raw(waker: RawWaker) -> Waker
```

`impl Waker`. Stable since 1.36.0; const since 1.82.0.

Creates a new `Waker` from [`RawWaker`](../raw-waker-struct.md).

### Safety

The behavior of the returned `Waker` is undefined if the contract defined
in [`RawWaker`](../raw-waker-struct.md)'s and [`RawWakerVTable`](../raw-waker-vtable-struct.md)'s documentation is not upheld.

(Authors wishing to avoid unsafe code may implement the [`Wake`](../../../alloc/task/wake-trait.md) trait instead, at the
cost of a required heap allocation.)

## `from_fn_ptr`

```rust
#[must_use]
pub const fn from_fn_ptr(f: fn()) -> Self
```

`impl Waker`. Nightly-only: `waker_from_fn_ptr`.

Constructs a `Waker` from a function pointer.

Source: [`wake.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/task/wake.rs#L514).
