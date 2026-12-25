# `std::sync::poison::RwLock` struct

`std::sync::poison::RwLock`, also `std::sync::RwLock`.

```rust
pub struct RwLock<T: ?Sized> { /* private fields */ }
```

Stable since 1.0.0.

A reader-writer lock

This type of lock allows a number of readers or at most one writer at any
point in time. The write portion of this lock typically allows modification
of the underlying data (exclusive access) and the read portion of this lock
typically allows for read-only access (shared access).

In comparison, a [`Mutex`](../mutex-struct/mutex-struct-and-examples.md) does not distinguish between readers or writers
that acquire the lock, therefore blocking any threads waiting for the lock to
become available. An `RwLock` will allow multiple readers to acquire the
lock as long as a writer is not holding the lock.

The priority policy of the lock is dependent on the underlying operating
system's implementation, and this type does not guarantee that any
particular policy will be used. In particular, a writer which is waiting to
acquire the lock in `write` might or might not block concurrent calls to
`read`, e.g.:

Potential deadlock example

```text
// Thread 1              |  // Thread 2
let _rg1 = lock.read();  |
                         |  // will block
                         |  let _wg = lock.write();
// may deadlock          |
let _rg2 = lock.read();  |
```

The type parameter `T` represents the data that this lock protects. It is
required that `T` satisfies [`Send`](../../../../core/marker/send-trait.md) to be shared across threads and
[`Sync`](../../../../core/marker/sync-trait.md) to allow concurrent access through readers. The RAII guards
returned from the locking methods implement [`Deref`](../../../../core/ops/deref-trait/deref-trait-and-example.md) (and [`DerefMut`](../../../../core/ops/deref-trait/deref-mut-trait.md)
for the `write` methods) to allow access to the content of the lock.

## Poisoning

An `RwLock`, like [`Mutex`](../mutex-struct/mutex-struct-and-examples.md), will [usually](../mutex-struct/poisoning.md#poisoning) become poisoned on a panic. Note,
however, that an `RwLock` may only be poisoned if a panic occurs while it is
locked exclusively (write mode). If a panic occurs in any reader, then the
lock will not be poisoned.

## Examples

```rust
use std::sync::{Arc, RwLock};
use std::thread;
use std::time::Duration;

let data = Arc::new(RwLock::new(5));

// Multiple readers can access in parallel.
for i in 0..3 {
    let lock_clone = Arc::clone(&data);

    thread::spawn(move || {
        let value = lock_clone.read().unwrap();

        println!("Reader {}: Read value {}, now holding lock...", i, *value);

        // Simulating a long read operation
        thread::sleep(Duration::from_secs(1));

        println!("Reader {}: Dropping lock.", i);
        // Read lock unlocked when going out of scope.
    });
}

thread::sleep(Duration::from_millis(100));  // Wait for readers to start

// While all readers can proceed, a call to .write() has to wait for
let mut writable_data = data.write().unwrap();
println!("Writer proceeds...");
*writable_data += 1;
```

Source: [`rwlock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/poison/rwlock.rs#L94).
