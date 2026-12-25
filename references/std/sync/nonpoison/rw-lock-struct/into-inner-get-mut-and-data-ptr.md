# `nonpoison::RwLock`: `into_inner`, `get_mut` and `data_ptr`

## `into_inner`

```rust
pub fn into_inner(self) -> T
where
    T: Sized,
```

`impl<T: ?Sized> RwLock<T>`. Nightly-only: `nonpoison_rwlock`.

Consumes this `RwLock`, returning the underlying data.

### Examples

```rust
#![feature(nonpoison_rwlock)]

use std::sync::nonpoison::RwLock;

let lock = RwLock::new(String::new());
{
    let mut s = lock.write();
    *s = "modified".to_owned();
}
assert_eq!(lock.into_inner(), "modified");
```

## `get_mut`

```rust
pub fn get_mut(&mut self) -> &mut T
```

`impl<T: ?Sized> RwLock<T>`. Nightly-only: `nonpoison_rwlock`.

Returns a mutable reference to the underlying data.

Since this call borrows the `RwLock` mutably, no actual locking needs to
take place -- the mutable borrow statically guarantees no new locks can be acquired
while this reference exists. Note that this method does not clear any previously abandoned
locks (e.g., via [`forget()`](../../../../core/mem/forget-and-forget-unsized.md) on a [`RwLockReadGuard`](../rw-lock-read-guard-struct.md) or [`RwLockWriteGuard`](../rw-lock-write-guard-struct/rw-lock-write-guard-struct.md)).

### Examples

```rust
#![feature(nonpoison_rwlock)]

use std::sync::nonpoison::RwLock;

let mut lock = RwLock::new(0);
*lock.get_mut() = 10;
assert_eq!(*lock.read(), 10);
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

Source: [`rwlock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/nonpoison/rwlock.rs#L460).
