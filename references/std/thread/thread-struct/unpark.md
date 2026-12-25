# `Thread`: `unpark`

```rust
pub fn unpark(&self)
```

`impl Thread`. Stable since 1.0.0.

Atomically makes the handle's token available if it is not already.

Every thread is equipped with some basic low-level blocking support, via
the [`park`](../park-function.md) function and the `unpark()` method. These can be used as a
more CPU-efficient implementation of a spinlock.

See the [park documentation](../park-function.md) for more details.

## Examples

```rust
use std::thread;
use std::time::Duration;
use std::sync::atomic::{AtomicBool, Ordering};

static QUEUED: AtomicBool = AtomicBool::new(false);

let parked_thread = thread::Builder::new()
    .spawn(|| {
        println!("Parking thread");
        QUEUED.store(true, Ordering::Release);
        thread::park();
        println!("Thread unparked");
    })
    .unwrap();

// Let some time pass for the thread to be spawned.
thread::sleep(Duration::from_millis(10));

// Wait until the other thread is queued.
// This is crucial! It guarantees that the `unpark` below is not consumed
// by some other code in the parked thread (e.g. inside `println!`).
while !QUEUED.load(Ordering::Acquire) {
    // Spinning is of course inefficient; in practice, this would more likely be
    // a dequeue where we have no work to do if there's nobody queued.
    std::hint::spin_loop();
}

println!("Unpark the thread");
parked_thread.thread().unpark();

parked_thread.join().unwrap();
```

Source: [`thread.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/thread.rs#L215).
