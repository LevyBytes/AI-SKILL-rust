# `ScopedJoinHandle`: `join` and `is_finished`

## `join`

```rust
pub fn join(self) -> Result<T>
```

`impl<'scope, T> ScopedJoinHandle<'scope, T>`. Stable since 1.63.0.

Waits for the associated thread to finish.

This function will return immediately if the associated thread has already finished.
Otherwise, it fully waits for the thread to finish, including all destructors
for thread-local variables that might be running after the main function of the thread.

In terms of [atomic memory orderings](../../../core/sync/atomic/atomic-module.md), the completion of the associated
thread synchronizes with this function returning.
In other words, all operations performed by that thread
[happen before](../../../unsafe-rust/concurrency/data-accesses.md)
all operations that happen after `join` returns.

If the associated thread panics, [`Err`](../../../core/result/result-enum/result-enum.md) is returned with the panic payload.

### Examples

```rust
use std::thread;

thread::scope(|s| {
    let t = s.spawn(|| {
        panic!("oh no");
    });
    assert!(t.join().is_err());
});
```

## `is_finished`

```rust
pub fn is_finished(&self) -> bool
```

`impl<'scope, T> ScopedJoinHandle<'scope, T>`. Stable since 1.63.0.

Checks if the associated thread has finished running its main function.

`is_finished` supports implementing a non-blocking join operation, by checking
`is_finished`, and calling `join` if it returns `true`. This function does not block. To
block while waiting on the thread to finish, use [`join`](#join).

This might return `true` for a brief moment after the thread's main
function has returned, but before the thread itself has stopped running.
However, once this returns `true`, [`join`](#join) can be expected
to return quickly, without blocking for any significant amount of time.

Source: [`scoped.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/scoped.rs#L322).
