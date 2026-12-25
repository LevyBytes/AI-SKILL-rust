# `std::sync::poison::RwLockWriteGuard` struct

`std::sync::poison::RwLockWriteGuard`, also `std::sync::RwLockWriteGuard`.

```rust
#[must_use = "if unused the RwLock will immediately unlock"]
pub struct RwLockWriteGuard<'rwlock, T: ?Sized + 'rwlock> { /* private fields */ }
```

Stable since 1.0.0.

RAII structure used to release the exclusive write access of a lock when
dropped.

This structure is created by the [`write`](../rw-lock-struct/write-and-try-write.md#write) and [`try_write`](../rw-lock-struct/write-and-try-write.md#try_write) methods
on [`RwLock`](../rw-lock-struct/rw-lock-struct.md).

## Trait implementations

```rust
impl<T: ?Sized> !Send for RwLockWriteGuard<'_, T>
impl<T: ?Sized + Sync> Sync for RwLockWriteGuard<'_, T>
impl<T: ?Sized> Drop for RwLockWriteGuard<'_, T>
impl<T: ?Sized> Deref for RwLockWriteGuard<'_, T>
impl<T: ?Sized> DerefMut for RwLockWriteGuard<'_, T>
impl<T: ?Sized + Debug> Debug for RwLockWriteGuard<'_, T>
impl<T: ?Sized + Display> Display for RwLockWriteGuard<'_, T>
```

Source: [`rwlock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/poison/rwlock.rs#L160).
