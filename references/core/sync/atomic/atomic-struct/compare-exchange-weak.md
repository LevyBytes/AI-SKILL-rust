# `AtomicPtr`: conditional store in a loop with `compare_exchange_weak`

```rust
pub fn compare_exchange_weak(
    &self,
    current: *mut T,
    new: *mut T,
    success: Ordering,
    failure: Ordering,
) -> Result<*mut T, *mut T>
```

`impl<T> Atomic<*mut T>`. Stable since 1.10.0.

Stores a value into the pointer if the current value is the same as the `current` value.

Unlike [`AtomicPtr::compare_exchange`](compare-exchange.md), this function is allowed to spuriously fail even when the
comparison succeeds, which can result in more efficient code on some platforms. The
return value is a result indicating whether the new value was written and containing the
previous value.

`compare_exchange_weak` takes two [`Ordering`](../ordering-enum.md) arguments to describe the memory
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

let some_ptr = AtomicPtr::new(&mut 5);

let new = &mut 10;
let mut old = some_ptr.load(Ordering::Relaxed);
loop {
    match some_ptr.compare_exchange_weak(old, new, Ordering::SeqCst, Ordering::Relaxed) {
        Ok(_) => break,
        Err(x) => old = x,
    }
}
```

## Considerations

[Downsides of compare-and-swap operations: the ABA problem](compare-exchange.md#considerations).

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L2228).
