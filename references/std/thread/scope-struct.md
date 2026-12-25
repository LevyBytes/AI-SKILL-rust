# `std::thread::Scope` struct

```rust
pub struct Scope<'scope, 'env: 'scope> { /* private fields */ }
```

`std::thread::Scope`. Stable since 1.63.0.

A scope to spawn scoped threads in.

See [`scope`](scope-function.md) for details.

## `spawn`

```rust
pub fn spawn<F, T>(&'scope self, f: F) -> ScopedJoinHandle<'scope, T>
where
    F: FnOnce() -> T + Send + 'scope,
    T: Send + 'scope,
```

`impl<'scope, 'env> Scope<'scope, 'env>`. Stable since 1.63.0.

Spawns a new thread within a scope, returning a [`ScopedJoinHandle`](scoped-join-handle-struct/scoped-join-handle-struct.md) for it.

Unlike non-scoped threads, threads spawned with this function may
borrow non-`'static` data from outside the scope. See [`scope`](scope-function.md) for
details.

The join handle provides a [`join`](scoped-join-handle-struct/join-and-is-finished.md#join) method that can be used to join the spawned
thread. If the spawned thread panics, [`join`](scoped-join-handle-struct/join-and-is-finished.md#join) will return an [`Err`](../../core/result/result-enum/result-enum.md) containing
the panic payload.

If the join handle is dropped, the spawned thread will be implicitly joined at the
end of the scope. In that case, if the spawned thread panics, [`scope`](scope-function.md) will
panic after all threads are joined.

This function creates a thread with the default parameters of [`Builder`](builder-struct/builder-struct.md).
To specify the new thread's stack size or the name, use [`Builder::spawn_scoped`](builder-struct/spawn-scoped.md).

### Panics

Panics if the OS fails to create a thread; use [`Builder::spawn_scoped`](builder-struct/spawn-scoped.md)
to recover from such errors.

## Trait implementations

```rust
impl Debug for Scope<'_, '_>
```

Source: [`scoped.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/scoped.rs#L16).
