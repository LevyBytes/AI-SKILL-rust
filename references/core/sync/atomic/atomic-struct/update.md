# `AtomicPtr`: updating through a closure with `update`

```rust
pub fn update(
    &self,
    set_order: Ordering,
    fetch_order: Ordering,
    f: impl FnMut(*mut T) -> *mut T,
) -> *mut T
```

`impl<T> Atomic<*mut T>`. Stable since 1.95.0.

Fetches the value, and applies a function to it that returns a new value.
The new value is stored and the old value is returned.

See also: [`try_update`](try-update-and-fetch-update.md).

Note: This may call the function multiple times if the value has been changed from other threads in
the meantime, but the function will have been applied only once to the stored value.

`update` takes two [`Ordering`](../ordering-enum.md) arguments to describe the memory
ordering of this operation. The first describes the required ordering for
when the operation finally succeeds while the second describes the
required ordering for loads. These correspond to the success and failure
orderings of [`AtomicPtr::compare_exchange`](compare-exchange.md) respectively.

Using [`Acquire`](../ordering-enum.md) as success ordering makes the store part
of this operation [`Relaxed`](../ordering-enum.md), and using [`Release`](../ordering-enum.md) makes the final successful load
[`Relaxed`](../ordering-enum.md). The (failed) load ordering can only be [`SeqCst`](../ordering-enum.md), [`Acquire`](../ordering-enum.md) or [`Relaxed`](../ordering-enum.md).

**Note:** This method is only available on platforms that support atomic
operations on pointers.

## Considerations

This method is not magic; it is not provided by the hardware, and does not act like a
critical section or mutex.

It is implemented on top of an atomic [compare-and-swap operation](https://en.wikipedia.org/wiki/Compare-and-swap), and thus is subject to
the usual drawbacks of CAS operations. In particular, be careful of the [ABA problem](https://en.wikipedia.org/wiki/ABA_problem),
which is a particularly common pitfall for pointers!

## Examples

```rust

use std::sync::atomic::{AtomicPtr, Ordering};

let ptr: *mut _ = &mut 5;
let some_ptr = AtomicPtr::new(ptr);

let new: *mut _ = &mut 10;
let result = some_ptr.update(Ordering::SeqCst, Ordering::SeqCst, |_| new);
assert_eq!(result, ptr);
assert_eq!(some_ptr.load(Ordering::SeqCst), new);
```

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L2394).
