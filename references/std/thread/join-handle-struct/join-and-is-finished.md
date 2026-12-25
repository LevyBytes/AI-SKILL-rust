# `JoinHandle`: `join` and `is_finished`

## `join`

```rust
pub fn join(self) -> Result<T>
```

`impl<T> JoinHandle<T>`. Stable since 1.0.0.

Waits for the associated thread to finish.

This function will return immediately if the associated thread has already finished.
Otherwise, it fully waits for the thread to finish, including all destructors
for thread-local variables that might be running after the main function of the thread.

In terms of [atomic memory orderings](../../../core/sync/atomic/atomic-module.md), the completion of the associated
thread synchronizes with this function returning. In other words, all
operations performed by that thread [happen
before](../../../unsafe-rust/concurrency/data-accesses.md) all
operations that happen after `join` returns.

If the associated thread panics, [`Err`](../../../core/result/result-enum/result-enum.md) is returned with the parameter given
to [`panic!`](../../macros/panic-macro.md) (though see the Notes below).

### Panics

This function may panic on some platforms if a thread attempts to join
itself or otherwise may create a deadlock with joining threads.

### Examples

```rust
use std::thread;

let builder = thread::Builder::new();

let join_handle: thread::JoinHandle<_> = builder.spawn(|| {
    // some work here
}).unwrap();
join_handle.join().expect("Couldn't join on the associated thread");
```

### Notes

If a "foreign" unwinding operation (e.g. an exception thrown from C++
code, or a `panic!` in Rust code compiled or linked with a different
runtime) unwinds all the way to the thread root, the process may be
aborted; see the Notes on [`thread::spawn`](../spawn-function.md). If the process is not
aborted, this function will return a `Result::Err` containing an opaque
type.

## `is_finished`

```rust
pub fn is_finished(&self) -> bool
```

`impl<T> JoinHandle<T>`. Stable since 1.61.0.

Checks if the associated thread has finished running its main function.

`is_finished` supports implementing a non-blocking join operation, by checking
`is_finished`, and calling `join` if it returns `true`. This function does not block. To
block while waiting on the thread to finish, use [`join`](#join).

This might return `true` for a brief moment after the thread's main
function has returned, but before the thread itself has stopped running.
However, once this returns `true`, [`join`](#join) can be expected
to return quickly, without blocking for any significant amount of time.

Source: [`join_handle.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/join_handle.rs#L149).
