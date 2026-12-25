# `nonpoison::MutexGuard`: `map` and `filter_map`

## `map`

```rust
pub fn map<U, F>(orig: Self, f: F) -> MappedMutexGuard<'a, U>
where
    F: FnOnce(&mut T) -> &mut U,
    U: ?Sized,
```

`impl<'a, T: ?Sized> MutexGuard<'a, T>`. Nightly-only: `mapped_lock_guards`.

Makes a [`MappedMutexGuard`](../mapped-mutex-guard-struct.md) for a component of the borrowed data, e.g.
an enum variant.

The `Mutex` is already locked, so this cannot fail.

This is an associated function that needs to be used as
`MutexGuard::map(...)`. A method would interfere with methods of the
same name on the contents of the `MutexGuard` used through `Deref`.

## `filter_map`

```rust
pub fn filter_map<U, F>(orig: Self, f: F) -> Result<MappedMutexGuard<'a, U>, Self>
where
    F: FnOnce(&mut T) -> Option<&mut U>,
    U: ?Sized,
```

`impl<'a, T: ?Sized> MutexGuard<'a, T>`. Nightly-only: `mapped_lock_guards`.

Makes a [`MappedMutexGuard`](../mapped-mutex-guard-struct.md) for a component of the borrowed data. The
original guard is returned as an `Err(...)` if the closure returns
`None`.

The `Mutex` is already locked, so this cannot fail.

This is an associated function that needs to be used as
`MutexGuard::filter_map(...)`. A method would interfere with methods of the
same name on the contents of the `MutexGuard` used through `Deref`.

Source: [`mutex.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/nonpoison/mutex.rs#L510).
