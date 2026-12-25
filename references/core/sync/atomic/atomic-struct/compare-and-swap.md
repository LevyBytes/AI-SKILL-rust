# `AtomicPtr`: deprecated `compare_and_swap` and its replacement

```rust
pub fn compare_and_swap(&self, current: *mut T, new: *mut T, order: Ordering) -> *mut T
```

`impl<T> Atomic<*mut T>`. Stable since 1.0.0. Deprecated since 1.50.0: Use `compare_exchange` or `compare_exchange_weak` instead.

Stores a value into the pointer if the current value is the same as the `current` value.

The return value is always the previous value. If it is equal to `current`, then the value
was updated.

`compare_and_swap` also takes an [`Ordering`](../ordering-enum.md) argument which describes the memory
ordering of this operation. Notice that even when using [`AcqRel`](../ordering-enum.md), the operation
might fail and hence just perform an `Acquire` load, but not have `Release` semantics.
Using [`Acquire`](../ordering-enum.md) makes the store part of this operation [`Relaxed`](../ordering-enum.md) if it
happens, and using [`Release`](../ordering-enum.md) makes the load part [`Relaxed`](../ordering-enum.md).

**Note:** This method is only available on platforms that support atomic
operations on pointers.

## Migrating to `compare_exchange` and `compare_exchange_weak`

`compare_and_swap` is equivalent to `compare_exchange` with the following mapping for
memory orderings:

Original | Success | Failure
-------- | ------- | -------
Relaxed  | Relaxed | Relaxed
Acquire  | Acquire | Acquire
Release  | Release | Relaxed
AcqRel   | AcqRel  | Acquire
SeqCst   | SeqCst  | SeqCst

`compare_and_swap` and `compare_exchange` also differ in their return type. You can use
`compare_exchange(...).unwrap_or_else(|x| x)` to recover the behavior of `compare_and_swap`,
but in most cases it is more idiomatic to check whether the return value is `Ok` or `Err`
rather than to infer success vs failure based on the value that was read.

During migration, consider whether it makes sense to use `compare_exchange_weak` instead.
`compare_exchange_weak` is allowed to fail spuriously even when the comparison succeeds,
which allows the compiler to generate better assembly code when the compare and swap
is used in a loop.

## Examples

```rust
use std::sync::atomic::{AtomicPtr, Ordering};

let ptr = &mut 5;
let some_ptr = AtomicPtr::new(ptr);

let other_ptr = &mut 10;

let value = some_ptr.compare_and_swap(ptr, other_ptr, Ordering::Relaxed);
```

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L2109).
