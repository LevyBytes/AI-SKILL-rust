# `std::sync::mpmc::Receiver` struct

`std::sync::mpmc::Receiver`.

```rust
pub struct Receiver<T> { /* private fields */ }
```

Nightly-only: `mpmc_channel`.

The receiving half of Rust's [`channel`](../channel-function.md) (or [`sync_channel`](../sync-channel-function.md)) type.
Different threads can share this `Receiver` by cloning it.

Messages sent to the channel can be retrieved using [`recv`](recv.md).

## Examples

```rust
#![feature(mpmc_channel)]

use std::sync::mpmc::channel;
use std::thread;
use std::time::Duration;

let (send, recv) = channel();

let tx_thread = thread::spawn(move || {
    send.send("Hello world!").unwrap();
    thread::sleep(Duration::from_secs(2)); // block for two seconds
    send.send("Delayed for 2 seconds").unwrap();
});

let (rx1, rx2) = (recv.clone(), recv.clone());
let rx_thread_1 = thread::spawn(move || {
    println!("{}", rx1.recv().unwrap()); // Received immediately
});
let rx_thread_2 = thread::spawn(move || {
    println!("{}", rx2.recv().unwrap()); // Received after 2 seconds
});

tx_thread.join().unwrap();
rx_thread_1.join().unwrap();
rx_thread_2.join().unwrap();
```

## Trait implementations

```rust
impl<'a, T> IntoIterator for &'a Receiver<T>
impl<T> IntoIterator for Receiver<T>
impl<T: Send> Send for Receiver<T>
impl<T: Send> Sync for Receiver<T>
impl<T> UnwindSafe for Receiver<T>
impl<T> RefUnwindSafe for Receiver<T>
impl<T> Drop for Receiver<T>
impl<T> Clone for Receiver<T>
impl<T> Debug for Receiver<T>
```

Source: [`mpmc`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpmc/mod.rs#L734).
