# `std::sync::mpsc::Receiver` struct

`std::sync::mpsc::Receiver`.

```rust
pub struct Receiver<T> { /* private fields */ }
```

Stable since 1.0.0.

The receiving half of Rust's [`channel`](../channel-function.md) (or [`sync_channel`](../sync-channel-function.md)) type.
This half can only be owned by one thread.

Messages sent to the channel can be retrieved using [`recv`](recv.md).

## Examples

```rust
use std::sync::mpsc::channel;
use std::thread;
use std::time::Duration;

let (send, recv) = channel();

thread::spawn(move || {
    send.send("Hello world!").unwrap();
    thread::sleep(Duration::from_secs(2)); // block for two seconds
    send.send("Delayed for 2 seconds").unwrap();
});

println!("{}", recv.recv().unwrap()); // Received immediately
println!("Waiting...");
println!("{}", recv.recv().unwrap()); // Received after 2 seconds
```

## Trait implementations

```rust
impl<T: Send> Send for Receiver<T>
impl<T> !Sync for Receiver<T>
impl<'a, T> IntoIterator for &'a Receiver<T>
impl<T> IntoIterator for Receiver<T>
impl<T> Debug for Receiver<T>
```

Source: [`mpsc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpsc.rs#L181).
