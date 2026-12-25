# `AtomicPtr`: conditional store with `compare_exchange`

```rust
pub fn compare_exchange(
    &self,
    current: *mut T,
    new: *mut T,
    success: Ordering,
    failure: Ordering,
) -> Result<*mut T, *mut T>
```

`impl<T> Atomic<*mut T>`. Stable since 1.10.0.

Stores a value into the pointer if the current value is the same as the `current` value.

The return value is a result indicating whether the new value was written and containing
the previous value. On success this value is guaranteed to be equal to `current`.

`compare_exchange` takes two [`Ordering`](../ordering-enum.md) arguments to describe the memory
ordering of this operation. `success` describes the required ordering for the
read-modify-write operation that takes place if the comparison with `current` succeeds.
`failure` describes the required ordering for the load operation that takes place when
the comparison fails. Using [`Acquire`](../ordering-enum.md) as success ordering makes the store part
of this operation [`Relaxed`](../ordering-enum.md), and using [`Release`](../ordering-enum.md) makes the successful load
[`Relaxed`](../ordering-enum.md). The failure ordering can only be [`SeqCst`](../ordering-enum.md), [`Acquire`](../ordering-enum.md) or [`Relaxed`](../ordering-enum.md).

**Note:** This method is only available on platforms that support atomic
operations on pointers.

## Examples

```rust
use std::sync::atomic::{AtomicPtr, Ordering};

let ptr = &mut 5;
let some_ptr = AtomicPtr::new(ptr);

let other_ptr = &mut 10;

let value = some_ptr.compare_exchange(ptr, other_ptr,
                                      Ordering::SeqCst, Ordering::Relaxed);
```

## Considerations

`compare_exchange` is a [compare-and-swap operation](https://en.wikipedia.org/wiki/Compare-and-swap) and thus exhibits the usual downsides
of CAS operations. In particular, a load of the value followed by a successful
`compare_exchange` with the previous load *does not ensure* that other threads have not
changed the value in the interim. This is usually important when the *equality* check in
the `compare_exchange` is being used to check the *identity* of a value, but equality
does not necessarily imply identity. This is a particularly common case for pointers, as
a pointer holding the same address does not imply that the same object exists at that
address! In this case, `compare_exchange` can lead to the [ABA problem](https://en.wikipedia.org/wiki/ABA_problem).

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L2164).
