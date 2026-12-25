# `AtomicPtr`: replacing the pointer with `swap`

```rust
pub fn swap(&self, ptr: *mut T, order: Ordering) -> *mut T
```

`impl<T> Atomic<*mut T>`. Stable since 1.0.0; const is nightly-only: `const_atomic`.

Stores a value into the pointer, returning the previous value.

`swap` takes an [`Ordering`](../ordering-enum.md) argument which describes the memory ordering
of this operation. All ordering modes are possible. Note that using
[`Acquire`](../ordering-enum.md) makes the store part of this operation [`Relaxed`](../ordering-enum.md), and
using [`Release`](../ordering-enum.md) makes the load part [`Relaxed`](../ordering-enum.md).

**Note:** This method is only available on platforms that support atomic
operations on pointers.

## Examples

```rust
use std::sync::atomic::{AtomicPtr, Ordering};

let ptr = &mut 5;
let some_ptr = AtomicPtr::new(ptr);

let other_ptr = &mut 10;

let value = some_ptr.swap(other_ptr, Ordering::Relaxed);
```

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L2046).
