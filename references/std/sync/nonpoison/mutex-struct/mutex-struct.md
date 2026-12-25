# `std::sync::nonpoison::Mutex` struct

`std::sync::nonpoison::Mutex`.

```rust
pub struct Mutex<T: ?Sized> { /* private fields */ }
```

Nightly-only: `nonpoison_mutex`.

A mutual exclusion primitive useful for protecting shared data that does not keep track of
lock poisoning.

For more information about mutexes, check out the documentation for the poisoning variant of
this lock at [`poison::Mutex`](../../poison/mutex-struct/mutex-struct-and-examples.md).

## Examples

Note that this `Mutex` does **not** propagate threads that panic while holding the lock via
poisoning. If you need this functionality, see [`poison::Mutex`](../../poison/mutex-struct/mutex-struct-and-examples.md).

```rust
#![feature(nonpoison_mutex)]

use std::thread;
use std::sync::{Arc, nonpoison::Mutex};

let mutex = Arc::new(Mutex::new(0u32));
let mut handles = Vec::new();

for n in 0..10 {
    let m = Arc::clone(&mutex);
    let handle = thread::spawn(move || {
        let mut guard = m.lock();
        *guard += 1;
        panic!("panic from thread {n} {guard}")
    });
    handles.push(handle);
}

for h in handles {
    let _ = h.join();
}

println!("Finished, locked {} times", mutex.lock());
```

## Trait implementations

```rust
impl<T: ?Sized + Send> Send for Mutex<T>
impl<T: ?Sized + Send> Sync for Mutex<T>
impl<T> From<T> for Mutex<T>
impl<T: Default> Default for Mutex<T>
impl<T: ?Sized + Debug> Debug for Mutex<T>
```

Source: [`mutex.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/nonpoison/mutex.rs#L50).
