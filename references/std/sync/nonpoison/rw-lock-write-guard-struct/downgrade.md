# `std::sync::nonpoison::RwLockWriteGuard`: `downgrade`

```rust
pub fn downgrade(s: Self) -> RwLockReadGuard<'rwlock, T>
```

`impl<'rwlock, T: ?Sized> RwLockWriteGuard<'rwlock, T>`. Nightly-only: `nonpoison_rwlock`.

Downgrades a write-locked `RwLockWriteGuard` into a read-locked [`RwLockReadGuard`](../rw-lock-read-guard-struct.md).

Since we have the `RwLockWriteGuard`, the [`RwLock`](../rw-lock-struct/rw-lock-struct.md) must already be locked for writing, so
this method cannot fail.

After downgrading, other readers will be allowed to read the protected data.

## Examples

`downgrade` takes ownership of the `RwLockWriteGuard` and returns a [`RwLockReadGuard`](../rw-lock-read-guard-struct.md).

```rust
#![feature(nonpoison_rwlock)]

use std::sync::nonpoison::{RwLock, RwLockWriteGuard};

let rw = RwLock::new(0);

let mut write_guard = rw.write();
*write_guard = 42;

let read_guard = RwLockWriteGuard::downgrade(write_guard);
assert_eq!(42, *read_guard);
```

`downgrade` will _atomically_ change the state of the [`RwLock`](../rw-lock-struct/rw-lock-struct.md) from exclusive mode into
shared mode. This means that it is impossible for another writing thread to get in between a
thread calling `downgrade` and any reads it performs after downgrading.

```rust
#![feature(nonpoison_rwlock)]

use std::sync::Arc;
use std::sync::nonpoison::{RwLock, RwLockWriteGuard};

let rw = Arc::new(RwLock::new(1));

// Put the lock in write mode.
let mut main_write_guard = rw.write();

let rw_clone = rw.clone();
let evil_handle = std::thread::spawn(move || {
    // This will not return until the main thread drops the `main_read_guard`.
    let mut evil_guard = rw_clone.write();

    assert_eq!(*evil_guard, 2);
    *evil_guard = 3;
});

*main_write_guard = 2;

// Atomically downgrade the write guard into a read guard.
let main_read_guard = RwLockWriteGuard::downgrade(main_write_guard);

// Since `downgrade` is atomic, the writer thread cannot have changed the protected data.
assert_eq!(*main_read_guard, 2, "`downgrade` was not atomic");
#
# drop(main_read_guard);
# evil_handle.join().unwrap();
#
# let final_check = rw.read();
# assert_eq!(*final_check, 3);
```

Source: [`rwlock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/nonpoison/rwlock.rs#L754).
