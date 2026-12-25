# `RwLockWriteGuard`: `map` and `filter_map`

## `map`

```rust
pub fn map<U, F>(orig: Self, f: F) -> MappedRwLockWriteGuard<'rwlock, U>
where
    F: FnOnce(&mut T) -> &mut U,
    U: ?Sized,
```

`impl<'rwlock, T: ?Sized> RwLockWriteGuard<'rwlock, T>`. Nightly-only: `mapped_lock_guards`.

Makes a [`MappedRwLockWriteGuard`](../mapped-rwlock-write-guard-struct.md) for a component of the borrowed data, e.g.
an enum variant.

The `RwLock` is already locked for writing, so this cannot fail.

This is an associated function that needs to be used as
`RwLockWriteGuard::map(...)`. A method would interfere with methods of
the same name on the contents of the `RwLockWriteGuard` used through
`Deref`.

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

`impl<'rwlock, T: ?Sized> RwLockWriteGuard<'rwlock, T>`. Nightly-only: `mapped_lock_guards`.

Makes a [`MappedRwLockWriteGuard`](../mapped-rwlock-write-guard-struct.md) for a component of the borrowed data. The
original guard is returned as an `Err(...)` if the closure returns
`None`.

The `RwLock` is already locked for writing, so this cannot fail.

This is an associated function that needs to be used as
`RwLockWriteGuard::filter_map(...)`. A method would interfere with methods
of the same name on the contents of the `RwLockWriteGuard` used through
`Deref`.

### Panics

If the closure panics, the guard will be dropped (unlocked) and the RwLock will be poisoned.

Source: [`rwlock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/poison/rwlock.rs#L911).
