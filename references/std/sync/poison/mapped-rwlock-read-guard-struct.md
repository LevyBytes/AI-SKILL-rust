# `std::sync::poison::MappedRwLockReadGuard` struct

```rust
#[must_use = "if unused the RwLock will immediately unlock"]
pub struct MappedRwLockReadGuard<'rwlock, T: ?Sized + 'rwlock> { /* private fields */ }
```

`std::sync::poison::MappedRwLockReadGuard`, also `std::sync::MappedRwLockReadGuard`. Nightly-only: `mapped_lock_guards`.

RAII structure used to release the shared read access of a lock when
dropped, which can point to a subfield of the protected data.

This structure is created by the [`map`](rw-lock-read-guard-struct.md#map) and [`filter_map`](rw-lock-read-guard-struct.md#filter_map) methods
on [`RwLockReadGuard`](rw-lock-read-guard-struct.md).

## `map`

```rust
pub fn map<U, F>(orig: Self, f: F) -> MappedRwLockReadGuard<'rwlock, U>
where
    F: FnOnce(&T) -> &U,
    U: ?Sized,
```

`impl<'rwlock, T: ?Sized> MappedRwLockReadGuard<'rwlock, T>`. Nightly-only: `mapped_lock_guards`.

Makes a `MappedRwLockReadGuard` for a component of the borrowed data,
e.g. an enum variant.

The `RwLock` is already locked for reading, so this cannot fail.

This is an associated function that needs to be used as
`MappedRwLockReadGuard::map(...)`. A method would interfere with
methods of the same name on the contents of the `MappedRwLockReadGuard`
used through `Deref`.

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

`impl<'rwlock, T: ?Sized> MappedRwLockReadGuard<'rwlock, T>`. Nightly-only: `mapped_lock_guards`.

Makes a `MappedRwLockReadGuard` for a component of the borrowed data.
The original guard is returned as an `Err(...)` if the closure returns
`None`.

The `RwLock` is already locked for reading, so this cannot fail.

This is an associated function that needs to be used as
`MappedRwLockReadGuard::filter_map(...)`. A method would interfere with
methods of the same name on the contents of the `MappedRwLockReadGuard`
used through `Deref`.

### Panics

If the closure panics, the guard will be dropped (unlocked) and the RwLock will not be
poisoned.

## Trait implementations

```rust
impl<T: ?Sized> !Send for MappedRwLockReadGuard<'_, T>
impl<T: ?Sized + Sync> Sync for MappedRwLockReadGuard<'_, T>
impl<T: ?Sized> Drop for MappedRwLockReadGuard<'_, T>
impl<T: ?Sized> Deref for MappedRwLockReadGuard<'_, T>
impl<T: ?Sized + Debug> Debug for MappedRwLockReadGuard<'_, T>
impl<T: ?Sized + Display> Display for MappedRwLockReadGuard<'_, T>
```

Source: [`rwlock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/poison/rwlock.rs#L187).
