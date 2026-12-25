# `std::thread` module: spawning and joining a thread

## Spawning a thread

A new thread can be spawned using the [`thread::spawn`](spawn-function.md) function:

```rust
use std::thread;

thread::spawn(move || {
    // some work here
});
```

In this example, the spawned thread is "detached," which means that there is
no way for the program to learn when the spawned thread completes or otherwise
terminates.

To learn when a thread completes, it is necessary to capture the [`JoinHandle`](join-handle-struct/join-handle-struct.md)
object that is returned by the call to [`spawn`](spawn-function.md), which provides
a `join` method that allows the caller to wait for the completion of the
spawned thread:

```rust
use std::thread;

let thread_join_handle = thread::spawn(move || {
    // some work here
});
// some work here
let res = thread_join_handle.join();
```

The [`join`](join-handle-struct/join-and-is-finished.md#join) method returns a [`thread::Result`](result-alias.md) containing [`Ok`](../../core/result/result-enum/result-enum.md) of the final
value produced by the spawned thread, or [`Err`](../../core/result/result-enum/result-enum.md) of the value given to
a call to [`panic!`](../macros/panic-macro.md) if the thread panicked.

Note that there is no parent/child relationship between a thread that spawns a
new thread and the thread being spawned.  In particular, the spawned thread may or
may not outlive the spawning thread, unless the spawning thread is the main thread.

Source: [`thread`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/mod.rs).
