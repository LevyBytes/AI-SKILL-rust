# `Mutex`: `into_inner`, `get_mut` and `data_ptr`

## `into_inner`

```rust
pub fn into_inner(self) -> LockResult<T>
where
    T: Sized,
```

`impl<T: ?Sized> Mutex<T>`. Stable since 1.6.0.

Consumes this mutex, returning the underlying data.

### Errors

If another user of this mutex panicked while holding the mutex, then
this call will return an error containing the underlying data
instead.

### Examples

```rust
use std::sync::Mutex;

let mutex = Mutex::new(0);
assert_eq!(mutex.into_inner().unwrap(), 0);
```

## `get_mut`

```rust
pub fn get_mut(&mut self) -> LockResult<&mut T>
```

`impl<T: ?Sized> Mutex<T>`. Stable since 1.6.0.

Returns a mutable reference to the underlying data.

Since this call borrows the `Mutex` mutably, no actual locking needs to
take place -- the mutable borrow statically guarantees no new locks can be acquired
while this reference exists. Note that this method does not clear any previous abandoned locks
(e.g., via [`forget()`](../../../../core/mem/forget-and-forget-unsized.md) on a [`MutexGuard`](../mutex-guard-struct/mutex-guard-struct.md)).

### Errors

If another user of this mutex panicked while holding the mutex, then
this call will return an error containing a mutable reference to the
underlying data instead.

### Examples

```rust
use std::sync::Mutex;

let mut mutex = Mutex::new(0);
*mutex.get_mut().unwrap() = 10;
assert_eq!(*mutex.lock().unwrap(), 10);
```

## `data_ptr`

```rust
pub const fn data_ptr(&self) -> *mut T
```

`impl<T: ?Sized> Mutex<T>`. Nightly-only: `mutex_data_ptr`.

Returns a raw pointer to the underlying data.

The returned pointer is always non-null and properly aligned, but it is
the user's responsibility to ensure that any reads and writes through it
are properly synchronized to avoid data races, and that it is not read
or written through after the mutex is dropped.

Source: [`mutex.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/poison/mutex.rs#L631).
