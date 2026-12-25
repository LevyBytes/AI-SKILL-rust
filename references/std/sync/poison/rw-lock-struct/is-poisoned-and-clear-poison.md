# `RwLock`: `is_poisoned` and `clear_poison`

## `is_poisoned`

```rust
pub fn is_poisoned(&self) -> bool
```

`impl<T: ?Sized> RwLock<T>`. Stable since 1.2.0.

Determines whether the lock is poisoned.

If another thread is active, the lock can still become poisoned at any
time. You should not trust a `false` value for program correctness
without additional synchronization.

### Examples

```rust
use std::sync::{Arc, RwLock};
use std::thread;

let lock = Arc::new(RwLock::new(0));
let c_lock = Arc::clone(&lock);

let _ = thread::spawn(move || {
    let _lock = c_lock.write().unwrap();
    panic!(); // the lock gets poisoned
}).join();
assert_eq!(lock.is_poisoned(), true);
```

## `clear_poison`

```rust
pub fn clear_poison(&self)
```

`impl<T: ?Sized> RwLock<T>`. Stable since 1.77.0.

Clear the poisoned state from a lock.

If the lock is poisoned, it will remain poisoned until this function is called. This allows
recovering from a poisoned state and marking that it has recovered. For example, if the
value is overwritten by a known-good value, then the lock can be marked as un-poisoned. Or
possibly, the value could be inspected to determine if it is in a consistent state, and if
so the poison is removed.

### Examples

```rust
use std::sync::{Arc, RwLock};
use std::thread;

let lock = Arc::new(RwLock::new(0));
let c_lock = Arc::clone(&lock);

let _ = thread::spawn(move || {
    let _lock = c_lock.write().unwrap();
    panic!(); // the lock gets poisoned
}).join();

assert_eq!(lock.is_poisoned(), true);
let guard = lock.write().unwrap_or_else(|mut e| {
    **e.get_mut() = 1;
    lock.clear_poison();
    e.into_inner()
});
assert_eq!(lock.is_poisoned(), false);
assert_eq!(*guard, 1);
```

Source: [`rwlock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/poison/rwlock.rs#L582).
