# `ReentrantLock`: `into_inner`, `get_mut` and `data_ptr`

## `into_inner`

```rust
pub fn into_inner(self) -> T
```

`impl<T> ReentrantLock<T>`. Nightly-only: `reentrant_lock`.

Consumes this lock, returning the underlying data.

### Examples

```rust
#![feature(reentrant_lock)]

use std::sync::ReentrantLock;

let lock = ReentrantLock::new(0);
assert_eq!(lock.into_inner(), 0);
```

## `get_mut`

```rust
pub fn get_mut(&mut self) -> &mut T
```

`impl<T: ?Sized> ReentrantLock<T>`. Nightly-only: `reentrant_lock`.

Returns a mutable reference to the underlying data.

Since this call borrows the `ReentrantLock` mutably, no actual locking
needs to take place -- the mutable borrow statically guarantees no locks
exist.

### Examples

```rust
#![feature(reentrant_lock)]
use std::sync::ReentrantLock;

let mut lock = ReentrantLock::new(0);
*lock.get_mut() = 10;
assert_eq!(*lock.lock(), 10);
```

## `data_ptr`

```rust
pub const fn data_ptr(&self) -> *const T
```

`impl<T: ?Sized> ReentrantLock<T>`. Nightly-only: `reentrant_lock_data_ptr`.

Returns a raw pointer to the underlying data.

The returned pointer is always non-null and properly aligned, but it is
the user's responsibility to ensure that any reads through it are
properly synchronized to avoid data races, and that it is not read
through after the lock is dropped.

Source: [`reentrant_lock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/reentrant_lock.rs#L250).
