# `std::sync::poison::PoisonError` struct

`std::sync::poison::PoisonError`, also `std::sync::PoisonError`.

```rust
pub struct PoisonError<T> { /* private fields */ }
```

Stable since 1.0.0.

A type of error which can be returned whenever a lock is acquired.

Both [`Mutex`](../mutex-struct/mutex-struct-and-examples.md)es and [`RwLock`](../rw-lock-struct/rw-lock-struct.md)s are poisoned whenever a thread fails while the lock
is held. The precise semantics for when a lock is poisoned is documented on
each lock. For a lock in the poisoned state, unless the state is cleared manually,
all future acquisitions will return this error.

## Examples

```rust
use std::sync::{Arc, Mutex};
use std::thread;

let mutex = Arc::new(Mutex::new(1));

// poison the mutex
let c_mutex = Arc::clone(&mutex);
let _ = thread::spawn(move || {
    let mut data = c_mutex.lock().unwrap();
    *data = 2;
    panic!();
}).join();

match mutex.lock() {
    Ok(_) => unreachable!(),
    Err(p_err) => {
        let data = p_err.get_ref();
        println!("recovered: {data}");
    }
};
```

## Trait implementations

```rust
impl<T> Debug for PoisonError<T>
impl<T> Display for PoisonError<T>
impl<T> Error for PoisonError<T>
impl<T> From<PoisonError<T>> for TryLockError<T>
```

Source: [`poison.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/poison.rs#L194).
