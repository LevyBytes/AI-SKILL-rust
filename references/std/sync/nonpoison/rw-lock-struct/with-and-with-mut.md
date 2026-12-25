# `nonpoison::RwLock`: `with` and `with_mut`

## `with`

```rust
pub fn with<F, R>(&self, f: F) -> R
where
    F: FnOnce(&T) -> R,
```

`impl<T: ?Sized> RwLock<T>`. Nightly-only: `lock_value_accessors`.

Locks this `RwLock` with shared read access to the underlying data by passing
a reference to the given closure.

This method acquires the lock, calls the provided closure with a reference
to the data, and returns the result of the closure. The lock is released after
the closure completes, even if it panics.

### Examples

```rust
#![feature(lock_value_accessors, nonpoison_rwlock)]

use std::sync::nonpoison::RwLock;

let rwlock = RwLock::new(2);
let result = rwlock.with(|data| *data + 3);

assert_eq!(result, 5);
```

## `with_mut`

```rust
pub fn with_mut<F, R>(&self, f: F) -> R
where
    F: FnOnce(&mut T) -> R,
```

`impl<T: ?Sized> RwLock<T>`. Nightly-only: `lock_value_accessors`.

Locks this `RwLock` with exclusive write access to the underlying data by passing
a mutable reference to the given closure.

This method acquires the lock, calls the provided closure with a mutable reference
to the data, and returns the result of the closure. The lock is released after
the closure completes, even if it panics.

### Examples

```rust
#![feature(lock_value_accessors, nonpoison_rwlock)]

use std::sync::nonpoison::RwLock;

let rwlock = RwLock::new(2);

let result = rwlock.with_mut(|data| {
    *data += 3;

    *data + 5
});

assert_eq!(*rwlock.read(), 5);
assert_eq!(result, 10);
```

Source: [`rwlock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/nonpoison/rwlock.rs#L523).
