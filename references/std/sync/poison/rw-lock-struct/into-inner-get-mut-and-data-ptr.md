# `RwLock`: `into_inner`, `get_mut` and `data_ptr`

## `into_inner`

```rust
pub fn into_inner(self) -> LockResult<T>
where
    T: Sized,
```

`impl<T: ?Sized> RwLock<T>`. Stable since 1.6.0.

Consumes this `RwLock`, returning the underlying data.

### Errors

This function will return an error containing the underlying data if
the `RwLock` is poisoned. An `RwLock` is poisoned whenever a writer
panics while holding an exclusive lock. An error will only be returned
if the lock would have otherwise been acquired.

### Examples

```rust
use std::sync::RwLock;

let lock = RwLock::new(String::new());
{
    let mut s = lock.write().unwrap();
    *s = "modified".to_owned();
}
assert_eq!(lock.into_inner().unwrap(), "modified");
```

## `get_mut`

```rust
pub fn get_mut(&mut self) -> LockResult<&mut T>
```

`impl<T: ?Sized> RwLock<T>`. Stable since 1.6.0.

Returns a mutable reference to the underlying data.

Since this call borrows the `RwLock` mutably, no actual locking needs to
take place -- the mutable borrow statically guarantees no new locks can be acquired
while this reference exists. Note that this method does not clear any previously abandoned
locks (e.g., via [`forget()`](../../../../core/mem/forget-and-forget-unsized.md) on a [`RwLockReadGuard`](../rw-lock-read-guard-struct.md) or [`RwLockWriteGuard`](../rw-lock-write-guard-struct/rw-lock-write-guard-struct.md)).

### Errors

This function will return an error containing a mutable reference to
the underlying data if the `RwLock` is poisoned. An `RwLock` is
poisoned whenever a writer panics while holding an exclusive lock.
An error will only be returned if the lock would have otherwise been
acquired.

### Examples

```rust
use std::sync::RwLock;

let mut lock = RwLock::new(0);
*lock.get_mut().unwrap() = 10;
assert_eq!(*lock.read().unwrap(), 10);
```

## `data_ptr`

```rust
pub const fn data_ptr(&self) -> *mut T
```

`impl<T: ?Sized> RwLock<T>`. Nightly-only: `rwlock_data_ptr`.

Returns a raw pointer to the underlying data.

The returned pointer is always non-null and properly aligned, but it is
the user's responsibility to ensure that any reads and writes through it
are properly synchronized to avoid data races, and that it is not read
or written through after the lock is dropped.

Source: [`rwlock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/poison/rwlock.rs#L645).
