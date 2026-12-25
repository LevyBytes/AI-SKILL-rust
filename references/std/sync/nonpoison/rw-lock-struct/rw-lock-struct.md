# `std::sync::nonpoison::RwLock` struct

`std::sync::nonpoison::RwLock`.

```rust
pub struct RwLock<T: ?Sized> { /* private fields */ }
```

Nightly-only: `nonpoison_rwlock`.

A reader-writer lock that does not keep track of lock poisoning.

For more information about reader-writer locks, check out the documentation for the poisoning
variant of this lock (which can be found at [`poison::RwLock`](../../poison/rw-lock-struct/rw-lock-struct.md)).

## Examples

```rust
#![feature(nonpoison_rwlock)]

use std::sync::nonpoison::RwLock;

let lock = RwLock::new(5);

// many reader locks can be held at once
{
    let r1 = lock.read();
    let r2 = lock.read();
    assert_eq!(*r1, 5);
    assert_eq!(*r2, 5);
} // read locks are dropped at this point

// only one write lock may be held, however
{
    let mut w = lock.write();
    *w += 1;
    assert_eq!(*w, 6);
} // write lock is dropped here
```

## Trait implementations

```rust
impl<T: ?Sized + Send> Send for RwLock<T>
impl<T: ?Sized + Send + Sync> Sync for RwLock<T>
impl<T: ?Sized + Debug> Debug for RwLock<T>
impl<T: Default> Default for RwLock<T>
impl<T> From<T> for RwLock<T>
```

Source: [`rwlock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/nonpoison/rwlock.rs#L43).
