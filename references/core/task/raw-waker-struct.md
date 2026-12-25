# `std::task::RawWaker` struct

```rust
pub struct RawWaker { /* private fields */ }
```

`std::task::RawWaker`, also `core::task::RawWaker`. Stable since 1.36.0.

A `RawWaker` allows the implementor of a task executor to create a [`Waker`](waker-struct/waker-struct.md)
or a [`LocalWaker`](local-waker-struct/local-waker-struct.md) which provides customized wakeup behavior.

It consists of a data pointer and a [virtual function pointer table (vtable)](https://en.wikipedia.org/wiki/Virtual_method_table)
that customizes the behavior of the `RawWaker`.

`RawWaker`s are unsafe to use.
Implementing the [`Wake`](../../alloc/task/wake-trait.md) trait is a safe alternative that requires memory allocation.

## `new`

```rust
#[must_use]
pub const fn new(data: *const (), vtable: &'static RawWakerVTable) -> RawWaker
```

`impl RawWaker`. Stable since 1.36.0; const since 1.36.0.

Creates a new `RawWaker` from the provided `data` pointer and `vtable`.

The `data` pointer can be used to store arbitrary data as required
by the executor. This could be e.g. a type-erased pointer to an `Arc`
that is associated with the task.
The value of this pointer will get passed to all functions that are part
of the `vtable` as the first parameter.

It is important to consider that the `data` pointer must point to a
thread safe type such as an `Arc<T: Send + Sync>`
when used to construct a [`Waker`](waker-struct/waker-struct.md). This restriction is lifted when
constructing a [`LocalWaker`](local-waker-struct/local-waker-struct.md), which allows using types that do not implement
[`Send + Sync`](../marker/send-trait.md) like `Rc<T>`.

The `vtable` customizes the behavior of a `Waker` which gets created
from a `RawWaker`. For each operation on the `Waker`, the associated
function in the `vtable` of the underlying `RawWaker` will be called.

## Trait implementations

```rust
impl StructuralPartialEq for RawWaker
impl PartialEq for RawWaker
impl Debug for RawWaker
```

Source: [`wake.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/task/wake.rs#L22).
