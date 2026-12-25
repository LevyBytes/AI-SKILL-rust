# `std::sync::mpsc::SyncSender` struct

`std::sync::mpsc::SyncSender`.

```rust
pub struct SyncSender<T> { /* private fields */ }
```

Stable since 1.0.0.

The sending-half of Rust's synchronous [`sync_channel`](../sync-channel-function.md) type.

Messages can be sent through this channel with [`send`](send.md) or [`try_send`](try-send.md).

[`send`](send.md) will block if there is no space in the internal buffer.

## Examples

```rust
use std::sync::mpsc::sync_channel;
use std::thread;

// Create a sync_channel with buffer size 2
let (sync_sender, receiver) = sync_channel(2);
let sync_sender2 = sync_sender.clone();

// First thread owns sync_sender
thread::spawn(move || {
    sync_sender.send(1).unwrap();
    sync_sender.send(2).unwrap();
});

// Second thread owns sync_sender2
thread::spawn(move || {
    sync_sender2.send(3).unwrap();
    // thread will now block since the buffer is full
    println!("Thread unblocked!");
});

let mut msg;

msg = receiver.recv().unwrap();
println!("message {msg} received");

// "Thread unblocked!" will be printed now

msg = receiver.recv().unwrap();
println!("message {msg} received");

msg = receiver.recv().unwrap();

println!("message {msg} received");
```

## Trait implementations

```rust
impl<T: Send> Send for SyncSender<T>
impl<T> Clone for SyncSender<T>
impl<T> Share for SyncSender<T>
impl<T> Debug for SyncSender<T>
```

Source: [`mpsc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpsc.rs#L399).
