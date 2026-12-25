# `std::sync::Mutex`: declaration and examples

```rust
pub struct Mutex<T: ?Sized> { /* private fields */ }
```

`std::sync::poison::Mutex`, also `std::sync::Mutex`.

Stable since 1.0.0.

A mutual exclusion primitive useful for protecting shared data

This mutex will block threads waiting for the lock to become available. The
mutex can be created via a [`new`](new-default-and-from.md#new) constructor. Each mutex has a type parameter
which represents the data that it is protecting. The data can only be accessed
through the RAII guards returned from [`lock`](lock-and-try-lock.md#lock) and [`try_lock`](lock-and-try-lock.md#try_lock), which
guarantees that the data is only ever accessed when the mutex is locked.

## Examples

```rust
use std::sync::{Arc, Mutex};
use std::thread;
use std::sync::mpsc::channel;

const N: usize = 10;

// Spawn a few threads to increment a shared variable (non-atomically), and
// let the main thread know once all increments are done.
//
// Here we're using an Arc to share memory among threads, and the data inside
// the Arc is protected with a mutex.
let data = Arc::new(Mutex::new(0));

let (tx, rx) = channel();
for _ in 0..N {
    let (data, tx) = (Arc::clone(&data), tx.clone());
    thread::spawn(move || {
        // The shared state can only be accessed once the lock is held.
        // Our non-atomic increment is safe because we're the only thread
        // which can access the shared state when the lock is held.
        //
        // We unwrap() the return value to assert that we are not expecting
        // threads to ever fail while holding the lock.
        let mut data = data.lock().unwrap();
        *data += 1;
        if *data == N {
            tx.send(()).unwrap();
        }
        // the lock is unlocked here when `data` goes out of scope.
    });
}

rx.recv().unwrap();
```

To recover from a poisoned mutex:

```rust
use std::sync::{Arc, Mutex};
use std::thread;

let lock = Arc::new(Mutex::new(0_u32));
let lock2 = Arc::clone(&lock);

let _ = thread::spawn(move || -> () {
    // This thread will acquire the mutex first, unwrapping the result of
    // `lock` because the lock has not been poisoned.
    let _guard = lock2.lock().unwrap();

    // This panic while holding the lock (`_guard` is in scope) will poison
    // the mutex.
    panic!();
}).join();

// The lock is poisoned by this point, but the returned result can be
// pattern matched on to return the underlying guard on both branches.
let mut guard = match lock.lock() {
    Ok(guard) => guard,
    Err(poisoned) => poisoned.into_inner(),
};

*guard += 1;
```

To unlock a mutex guard sooner than the end of the enclosing scope,
either create an inner scope or drop the guard manually.

The full example is in [mutex-struct-and-examples-example.rs](../../../../../assets/std/mutex-struct-and-examples-example.rs), 57 lines.

Source: [`mutex.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/poison/mutex.rs#L227).
