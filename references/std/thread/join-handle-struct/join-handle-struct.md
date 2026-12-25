# `std::thread::JoinHandle` struct

`std::thread::JoinHandle`.

```rust
pub struct JoinHandle<T>(/* private fields */);
```

Stable since 1.0.0.

An owned permission to join on a thread (block on its termination).

A `JoinHandle` *detaches* the associated thread when it is dropped, which
means that there is no longer any handle to the thread and no way to `join`
on it.

Due to platform restrictions, it is not possible to [`Clone`](../../../core/clone/clone-trait/clone-trait-and-additional-implementors.md) this
handle: the ability to join a thread is a uniquely-owned permission.

This `struct` is created by the [`thread::spawn`](../spawn-function.md) function and the
[`thread::Builder::spawn`](../builder-struct/spawn.md) method.

## Examples

Creation from [`thread::spawn`](../spawn-function.md):

```rust
use std::thread;

let join_handle: thread::JoinHandle<_> = thread::spawn(|| {
    // some work here
});
```

Creation from [`thread::Builder::spawn`](../builder-struct/spawn.md):

```rust
use std::thread;

let builder = thread::Builder::new();

let join_handle: thread::JoinHandle<_> = builder.spawn(|| {
    // some work here
}).unwrap();
```

A thread being detached and outliving the thread that spawned it:

```rust,no_run
use std::thread;
use std::time::Duration;

let original_thread = thread::spawn(|| {
    let _detached_thread = thread::spawn(|| {
        // Here we sleep to make sure that the first thread returns before.
        thread::sleep(Duration::from_millis(10));
        // This will be called, even though the JoinHandle is dropped.
        println!("♫ Still alive ♫");
    });
});

original_thread.join().expect("The thread being joined has panicked");
println!("Original thread is joined.");

// We make sure that the new thread has time to run, before the main
// thread returns.

thread::sleep(Duration::from_millis(1000));
```

## Trait implementations

```rust
impl<T> Send for JoinHandle<T>
impl<T> Sync for JoinHandle<T>
impl<T> Debug for JoinHandle<T>
impl<T> JoinHandleExt for JoinHandle<T>
impl<T> AsHandle for JoinHandle<T>
impl<T> From<JoinHandle<T>> for OwnedHandle
impl<T> AsRawHandle for JoinHandle<T>
impl<T> IntoRawHandle for JoinHandle<T>
```

Source: [`join_handle.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/join_handle.rs#L71).
