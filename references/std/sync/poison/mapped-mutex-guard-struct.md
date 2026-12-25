# `std::sync::poison::MappedMutexGuard` struct

```rust
#[must_use = "if unused the Mutex will immediately unlock"]
pub struct MappedMutexGuard<'a, T: ?Sized + 'a> { /* private fields */ }
```

`std::sync::poison::MappedMutexGuard`, also `std::sync::MappedMutexGuard`. Nightly-only: `mapped_lock_guards`.

An RAII mutex guard returned by `MutexGuard::map`, which can point to a
subfield of the protected data. When this structure is dropped (falls out
of scope), the lock will be unlocked.

The main difference between `MappedMutexGuard` and [`MutexGuard`](mutex-guard-struct/mutex-guard-struct.md) is that the
former cannot be used with [`Condvar`](condvar-struct/condvar-struct.md), since that
could introduce soundness issues if the locked object is modified by another
thread while the `Mutex` is unlocked.

The data protected by the mutex can be accessed through this guard via its
[`Deref`](../../../core/ops/deref-trait/deref-trait-and-example.md) and [`DerefMut`](../../../core/ops/deref-trait/deref-mut-trait.md) implementations.

This structure is created by the [`map`](mutex-guard-struct/map-and-filter-map.md#map) and [`filter_map`](mutex-guard-struct/map-and-filter-map.md#filter_map) methods on
[`MutexGuard`](mutex-guard-struct/mutex-guard-struct.md).

## `map`

```rust
pub fn map<U, F>(orig: Self, f: F) -> MappedMutexGuard<'a, U>
where
    F: FnOnce(&mut T) -> &mut U,
    U: ?Sized,
```

`impl<'a, T: ?Sized> MappedMutexGuard<'a, T>`. Nightly-only: `mapped_lock_guards`.

Makes a `MappedMutexGuard` for a component of the borrowed data, e.g.
an enum variant.

The `Mutex` is already locked, so this cannot fail.

This is an associated function that needs to be used as
`MappedMutexGuard::map(...)`. A method would interfere with methods of the
same name on the contents of the `MutexGuard` used through `Deref`.

## `filter_map`

```rust
pub fn filter_map<U, F>(orig: Self, f: F) -> Result<MappedMutexGuard<'a, U>, Self>
where
    F: FnOnce(&mut T) -> Option<&mut U>,
    U: ?Sized,
```

`impl<'a, T: ?Sized> MappedMutexGuard<'a, T>`. Nightly-only: `mapped_lock_guards`.

Makes a `MappedMutexGuard` for a component of the borrowed data. The
original guard is returned as an `Err(...)` if the closure returns
`None`.

The `Mutex` is already locked, so this cannot fail.

This is an associated function that needs to be used as
`MappedMutexGuard::filter_map(...)`. A method would interfere with methods of the
same name on the contents of the `MutexGuard` used through `Deref`.

## Trait implementations

```rust
impl<T: ?Sized> !Send for MappedMutexGuard<'_, T>
impl<T: ?Sized + Sync> Sync for MappedMutexGuard<'_, T>
impl<T: ?Sized> Deref for MappedMutexGuard<'_, T>
impl<T: ?Sized> DerefMut for MappedMutexGuard<'_, T>
impl<T: ?Sized> Drop for MappedMutexGuard<'_, T>
impl<T: ?Sized + Debug> Debug for MappedMutexGuard<'_, T>
impl<T: ?Sized + Display> Display for MappedMutexGuard<'_, T>
```

Source: [`mutex.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/poison/mutex.rs#L320).
