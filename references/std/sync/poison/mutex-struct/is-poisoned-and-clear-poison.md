# `Mutex`: `is_poisoned` and `clear_poison`

## `is_poisoned`

```rust
pub fn is_poisoned(&self) -> bool
```

`impl<T: ?Sized> Mutex<T>`. Stable since 1.2.0.

Determines whether the mutex is poisoned.

If another thread is active, the mutex can still become poisoned at any
time. You should not trust a `false` value for program correctness
without additional synchronization.

### Examples

```rust
use std::sync::{Arc, Mutex};
use std::thread;

let mutex = Arc::new(Mutex::new(0));
let c_mutex = Arc::clone(&mutex);

let _ = thread::spawn(move || {
    let _lock = c_mutex.lock().unwrap();
    panic!(); // the mutex gets poisoned
}).join();
assert_eq!(mutex.is_poisoned(), true);
```

## `clear_poison`

```rust
pub fn clear_poison(&self)
```

`impl<T: ?Sized> Mutex<T>`. Stable since 1.77.0.

Clear the poisoned state from a mutex.

If the mutex is poisoned, it will remain poisoned until this function is called. This
allows recovering from a poisoned state and marking that it has recovered. For example, if
the value is overwritten by a known-good value, then the mutex can be marked as
un-poisoned. Or possibly, the value could be inspected to determine if it is in a
consistent state, and if so the poison is removed.

### Examples

```rust
use std::sync::{Arc, Mutex};
use std::thread;

let mutex = Arc::new(Mutex::new(0));
let c_mutex = Arc::clone(&mutex);

let _ = thread::spawn(move || {
    let _lock = c_mutex.lock().unwrap();
    panic!(); // the mutex gets poisoned
}).join();

assert_eq!(mutex.is_poisoned(), true);
let x = mutex.lock().unwrap_or_else(|mut e| {
    **e.get_mut() = 1;
    mutex.clear_poison();
    e.into_inner()
});
assert_eq!(mutex.is_poisoned(), false);
assert_eq!(*x, 1);
```

Source: [`mutex.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/poison/mutex.rs#L572).
