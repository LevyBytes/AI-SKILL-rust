# `std::sync::poison::MutexGuard` struct

`std::sync::poison::MutexGuard`, also `std::sync::MutexGuard`.

```rust
#[must_use = "if unused the Mutex will immediately unlock"]
pub struct MutexGuard<'a, T: ?Sized + 'a> { /* private fields */ }
```

Stable since 1.0.0.

An RAII implementation of a "scoped lock" of a mutex. When this structure is
dropped (falls out of scope), the lock will be unlocked.

The data protected by the mutex can be accessed through this guard via its
[`Deref`](../../../../core/ops/deref-trait/deref-trait-and-example.md) and [`DerefMut`](../../../../core/ops/deref-trait/deref-mut-trait.md) implementations.

This structure is created by the [`lock`](../mutex-struct/lock-and-try-lock.md#lock) and [`try_lock`](../mutex-struct/lock-and-try-lock.md#try_lock) methods on
[`Mutex`](../mutex-struct/mutex-struct-and-examples.md).

## Trait implementations

```rust
impl<T: ?Sized> !Send for MutexGuard<'_, T>
impl<T: ?Sized + Sync> Sync for MutexGuard<'_, T>
impl<T: ?Sized> Deref for MutexGuard<'_, T>
impl<T: ?Sized> DerefMut for MutexGuard<'_, T>
impl<T: ?Sized> Drop for MutexGuard<'_, T>
impl<T: ?Sized + Debug> Debug for MutexGuard<'_, T>
impl<T: ?Sized + Display> Display for MutexGuard<'_, T>
```

Source: [`mutex.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/poison/mutex.rs#L277).
