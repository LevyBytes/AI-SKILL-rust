# `AtomicPtr`: updating through a closure that may decline with `try_update` and its old name `fetch_update`

## `fetch_update` for `Atomic<*mut T>`

```rust
pub fn fetch_update<F>(
    &self,
    set_order: Ordering,
    fetch_order: Ordering,
    f: F,
) -> Result<*mut T, *mut T>
where
    F: FnMut(*mut T) -> Option<*mut T>,
```

`impl<T> Atomic<*mut T>`. Stable since 1.53.0. Deprecated since 1.99.0: renamed to `try_update` for consistency.

An alias for `AtomicPtr::try_update`.

## `try_update` for `Atomic<*mut T>`

```rust
pub fn try_update(
    &self,
    set_order: Ordering,
    fetch_order: Ordering,
    f: impl FnMut(*mut T) -> Option<*mut T>,
) -> Result<*mut T, *mut T>
```

`impl<T> Atomic<*mut T>`. Stable since 1.95.0.

Fetches the value, and applies a function to it that returns an optional
new value. Returns a `Result` of `Ok(previous_value)` if the function
returned `Some(_)`, else `Err(previous_value)`.

See also: [`update`](update.md).

Note: This may call the function multiple times if the value has been
changed from other threads in the meantime, as long as the function
returns `Some(_)`, but the function will have been applied only once to
the stored value.

`try_update` takes two [`Ordering`](../ordering-enum.md) arguments to describe the memory
ordering of this operation. The first describes the required ordering for
when the operation finally succeeds while the second describes the
required ordering for loads. These correspond to the success and failure
orderings of [`AtomicPtr::compare_exchange`](compare-exchange.md) respectively.

[The success and the load ordering of the update](update.md).

**Note:** This method is only available on platforms that support atomic
operations on pointers.

### Considerations

This method is not magic; it is not provided by the hardware, and does not act like a
critical section or mutex.

It is implemented on top of an atomic [compare-and-swap operation](https://en.wikipedia.org/wiki/Compare-and-swap), and thus is subject to
the usual drawbacks of CAS operations. In particular, be careful of the [ABA problem](https://en.wikipedia.org/wiki/ABA_problem),
which is a particularly common pitfall for pointers!

### Examples

```rust
use std::sync::atomic::{AtomicPtr, Ordering};

let ptr: *mut _ = &mut 5;
let some_ptr = AtomicPtr::new(ptr);

let new: *mut _ = &mut 10;
assert_eq!(some_ptr.try_update(Ordering::SeqCst, Ordering::SeqCst, |_| None), Err(ptr));
let result = some_ptr.try_update(Ordering::SeqCst, Ordering::SeqCst, |x| {
    if x == ptr {
        Some(new)
    } else {
        None
    }
});
assert_eq!(result, Ok(ptr));
assert_eq!(some_ptr.load(Ordering::SeqCst), new);
```

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L2253).
