# `std::sync::poison::MappedRwLockWriteGuard` struct

```rust
#[must_use = "if unused the RwLock will immediately unlock"]
pub struct MappedRwLockWriteGuard<'rwlock, T: ?Sized + 'rwlock> { /* private fields */ }
```

`std::sync::poison::MappedRwLockWriteGuard`, also `std::sync::MappedRwLockWriteGuard`. Nightly-only: `mapped_lock_guards`.

RAII structure used to release the exclusive write access of a lock when
dropped, which can point to a subfield of the protected data.

This structure is created by the [`map`](rw-lock-write-guard-struct/map-and-filter-map.md#map) and [`filter_map`](rw-lock-write-guard-struct/map-and-filter-map.md#filter_map) methods
on [`RwLockWriteGuard`](rw-lock-write-guard-struct/rw-lock-write-guard-struct.md).

## `map`

```rust
pub fn map<U, F>(orig: Self, f: F) -> MappedRwLockWriteGuard<'rwlock, U>
where
    F: FnOnce(&mut T) -> &mut U,
    U: ?Sized,
```

`impl<'rwlock, T: ?Sized> MappedRwLockWriteGuard<'rwlock, T>`. Nightly-only: `mapped_lock_guards`.

Makes a `MappedRwLockWriteGuard` for a component of the borrowed data,
e.g. an enum variant.

The `RwLock` is already locked for writing, so this cannot fail.

This is an associated function that needs to be used as
`MappedRwLockWriteGuard::map(...)`. A method would interfere with
methods of the same name on the contents of the `MappedRwLockWriteGuard`
used through `Deref`.

### Panics

If the closure panics, the guard will be dropped (unlocked) and the RwLock will be poisoned.

## `filter_map`

```rust
pub fn filter_map<U, F>(
    orig: Self,
    f: F,
) -> Result<MappedRwLockWriteGuard<'rwlock, U>, Self>
where
    F: FnOnce(&mut T) -> Option<&mut U>,
    U: ?Sized,
```

`impl<'rwlock, T: ?Sized> MappedRwLockWriteGuard<'rwlock, T>`. Nightly-only: `mapped_lock_guards`.

Makes a `MappedRwLockWriteGuard` for a component of the borrowed data.
The original guard is returned as an `Err(...)` if the closure returns
`None`.

The `RwLock` is already locked for writing, so this cannot fail.

This is an associated function that needs to be used as
`MappedRwLockWriteGuard::filter_map(...)`. A method would interfere with
methods of the same name on the contents of the `MappedRwLockWriteGuard`
used through `Deref`.

### Panics

If the closure panics, the guard will be dropped (unlocked) and the RwLock will be poisoned.

## Trait implementations

```rust
impl<T: ?Sized> !Send for MappedRwLockWriteGuard<'_, T>
impl<T: ?Sized + Sync> Sync for MappedRwLockWriteGuard<'_, T>
impl<T: ?Sized> Drop for MappedRwLockWriteGuard<'_, T>
impl<T: ?Sized> Deref for MappedRwLockWriteGuard<'_, T>
impl<T: ?Sized> DerefMut for MappedRwLockWriteGuard<'_, T>
impl<T: ?Sized + Debug> Debug for MappedRwLockWriteGuard<'_, T>
impl<T: ?Sized + Display> Display for MappedRwLockWriteGuard<'_, T>
```

Source: [`rwlock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/poison/rwlock.rs#L218).
