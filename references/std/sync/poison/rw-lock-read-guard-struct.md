# `std::sync::poison::RwLockReadGuard` struct

```rust
#[must_use = "if unused the RwLock will immediately unlock"]
pub struct RwLockReadGuard<'rwlock, T: ?Sized + 'rwlock> { /* private fields */ }
```

`std::sync::poison::RwLockReadGuard`, also `std::sync::RwLockReadGuard`. Stable since 1.0.0.

RAII structure used to release the shared read access of a lock when
dropped.

This structure is created by the [`read`](rw-lock-struct/read-and-try-read.md#read) and [`try_read`](rw-lock-struct/read-and-try-read.md#try_read) methods on
[`RwLock`](rw-lock-struct/rw-lock-struct.md).

## `map`

```rust
pub fn map<U, F>(orig: Self, f: F) -> MappedRwLockReadGuard<'rwlock, U>
where
    F: FnOnce(&T) -> &U,
    U: ?Sized,
```

`impl<'rwlock, T: ?Sized> RwLockReadGuard<'rwlock, T>`. Nightly-only: `mapped_lock_guards`.

Makes a [`MappedRwLockReadGuard`](mapped-rwlock-read-guard-struct.md) for a component of the borrowed data, e.g.
an enum variant.

The `RwLock` is already locked for reading, so this cannot fail.

This is an associated function that needs to be used as
`RwLockReadGuard::map(...)`. A method would interfere with methods of
the same name on the contents of the `RwLockReadGuard` used through
`Deref`.

### Panics

If the closure panics, the guard will be dropped (unlocked) and the RwLock will not be
poisoned.

## `filter_map`

```rust
pub fn filter_map<U, F>(
    orig: Self,
    f: F,
) -> Result<MappedRwLockReadGuard<'rwlock, U>, Self>
where
    F: FnOnce(&T) -> Option<&U>,
    U: ?Sized,
```

`impl<'rwlock, T: ?Sized> RwLockReadGuard<'rwlock, T>`. Nightly-only: `mapped_lock_guards`.

Makes a [`MappedRwLockReadGuard`](mapped-rwlock-read-guard-struct.md) for a component of the borrowed data. The
original guard is returned as an `Err(...)` if the closure returns
`None`.

The `RwLock` is already locked for reading, so this cannot fail.

This is an associated function that needs to be used as
`RwLockReadGuard::filter_map(...)`. A method would interfere with methods
of the same name on the contents of the `RwLockReadGuard` used through
`Deref`.

### Panics

If the closure panics, the guard will be dropped (unlocked) and the RwLock will not be
poisoned.

## Trait implementations

```rust
impl<T: ?Sized> !Send for RwLockReadGuard<'_, T>
impl<T: ?Sized + Sync> Sync for RwLockReadGuard<'_, T>
impl<T: ?Sized> Drop for RwLockReadGuard<'_, T>
impl<T: ?Sized> Deref for RwLockReadGuard<'_, T>
impl<T: ?Sized + Debug> Debug for RwLockReadGuard<'_, T>
impl<T: ?Sized + Display> Display for RwLockReadGuard<'_, T>
```

Source: [`rwlock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/poison/rwlock.rs#L128).
