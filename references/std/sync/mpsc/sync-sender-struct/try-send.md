# `SyncSender`: `try_send`

```rust
pub fn try_send(&self, t: T) -> Result<(), TrySendError<T>>
```

`impl<T> SyncSender<T>`. Stable since 1.0.0.

Attempts to send a value on this channel without blocking.

This method differs from [`send`](send.md) by returning immediately if the
channel's buffer is full or no receiver is waiting to acquire some
data. Compared with [`send`](send.md), this function has two failure cases
instead of one (one for disconnection, one for a full buffer).

See [`send`](send.md) for notes about guarantees of whether the
receiver has received the data or not if this function is successful.

## Examples

```rust
use std::sync::mpsc::sync_channel;
use std::thread;

// Create a sync_channel with buffer size 1
let (sync_sender, receiver) = sync_channel(1);
let sync_sender2 = sync_sender.clone();

// First thread owns sync_sender
let handle1 = thread::spawn(move || {
    sync_sender.send(1).unwrap();
    sync_sender.send(2).unwrap();
    // Thread blocked
});

// Second thread owns sync_sender2
let handle2 = thread::spawn(move || {
    // This will return an error and send
    // no message if the buffer is full
    let _ = sync_sender2.try_send(3);
});

let mut msg;
msg = receiver.recv().unwrap();
println!("message {msg} received");

msg = receiver.recv().unwrap();
println!("message {msg} received");

// Third message may have never been sent
match receiver.try_recv() {
    Ok(msg) => println!("message {msg} received"),
    Err(_) => println!("the third message was never sent"),
}

// Wait for threads to complete
handle1.join().unwrap();
handle2.join().unwrap();
```

Source: [`mpsc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpsc.rs#L767).
