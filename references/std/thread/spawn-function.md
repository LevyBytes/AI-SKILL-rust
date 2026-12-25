# `std::thread::spawn` function

```rust
pub fn spawn<F, T>(f: F) -> JoinHandle<T>
where
    F: FnOnce() -> T + Send + 'static,
    T: Send + 'static,
```

`std::thread::spawn`. Stable since 1.0.0.

Spawns a new thread, returning a [`JoinHandle`](join-handle-struct/join-handle-struct.md) for it.

The join handle provides a [`join`](join-handle-struct/join-and-is-finished.md#join) method that can be used to join the spawned
thread. If the spawned thread panics, [`join`](join-handle-struct/join-and-is-finished.md#join) will return an [`Err`](../../core/result/result-enum/result-enum.md) containing
the argument given to [`panic!`](../macros/panic-macro.md).

If the join handle is dropped, the spawned thread will implicitly be *detached*.
In this case, the spawned thread may no longer be joined.
(It is the responsibility of the program to either eventually join threads it
creates or detach them; otherwise, a resource leak will result.)

This function creates a thread with the default parameters of [`Builder`](builder-struct/builder-struct.md).
To specify the new thread's stack size or the name, use [`Builder::spawn`](builder-struct/spawn.md).

As you can see in the signature of `spawn` there are two constraints on
both the closure given to `spawn` and its return value, let's explain them:

- The `'static` constraint means that the closure and its return value
  must have a lifetime of the whole program execution. The reason for this
  is that threads can outlive the lifetime they have been created in.

  Indeed if the thread, and by extension its return value, can outlive their
  caller, we need to make sure that they will be valid afterwards, and since
  we *can't* know when it will return we need to have them valid as long as
  possible, that is until the end of the program, hence the `'static`
  lifetime.
- The [`Send`](../../core/marker/send-trait.md) constraint is because the closure will need to be passed
  *by value* from the thread where it is spawned to the new thread. Its
  return value will need to be passed from the new thread to the thread
  where it is `join`ed.
  As a reminder, the [`Send`](../../core/marker/send-trait.md) marker trait expresses that it is safe to be
  passed from thread to thread. [`Sync`](../../core/marker/sync-trait.md) expresses that it is safe to have a
  reference be passed from thread to thread.

## Panics

Panics if the OS fails to create a thread; use [`Builder::spawn`](builder-struct/spawn.md)
to recover from such errors.

Source: [`functions.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/functions.rs#L125).
