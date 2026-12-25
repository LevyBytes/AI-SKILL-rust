# `std::thread::Thread`: declaration and how to get a handle

```rust
pub struct Thread { /* private fields */ }
```

`std::thread::Thread`.

Stable since 1.0.0.

A handle to a thread.

Threads are represented via the `Thread` type, which you can get in one of
two ways:

* By spawning a new thread, e.g., using the [`thread::spawn`](../spawn-function.md)
  function, and calling [`thread`](../join-handle-struct/thread.md) on the [`JoinHandle`](../join-handle-struct/join-handle-struct.md).
* By requesting the current thread, using the [`thread::current`](../current-and-current-id.md#current) function.

The [`thread::current`](../current-and-current-id.md#current) function is available even for threads not spawned
by the APIs of this module.

There is usually no need to create a `Thread` struct yourself, one
should instead use a function like `spawn` to create new threads, see the
docs of [`Builder`](../builder-struct/builder-struct.md) and [`spawn`](../spawn-function.md) for more details.

### Trait implementations

```rust
impl Clone for Thread
impl Debug for Thread
```

## The `Thread` type

Threads are represented via the `Thread` type, which you can get in one of
two ways:

* By spawning a new thread, e.g., using the [`thread::spawn`](../spawn-function.md)
  function, and calling [`thread`](../join-handle-struct/thread.md) on the [`JoinHandle`](../join-handle-struct/join-handle-struct.md).
* By requesting the current thread, using the [`thread::current`](../current-and-current-id.md#current) function.

The [`thread::current`](../current-and-current-id.md#current) function is available even for threads not spawned
by the APIs of this module.

Source: [`thread.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/thread.rs#L87), [`thread`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/mod.rs).
