# `SyncSender`: `send`

```rust
pub fn send(&self, t: T) -> Result<(), SendError<T>>
```

`impl<T> SyncSender<T>`. Stable since 1.0.0.

Sends a value on this synchronous channel.

This function will *block* until space in the internal buffer becomes
available or a receiver is available to hand off the message to.

Note that a successful send does *not* guarantee that the receiver will
ever see the data if there is a buffer on this channel. Items may be
enqueued in the internal buffer for the receiver to receive at a later
time. If the buffer size is 0, however, the channel becomes a rendezvous
channel and it guarantees that the receiver has indeed received
the data if this function returns success.

This function will never panic, but it may return [`Err`](../../../../core/result/result-enum/result-enum.md) if the
[`Receiver`](../receiver-struct/receiver-struct.md) has disconnected and is no longer able to receive
information.

## Examples

```rust
use std::sync::mpsc::sync_channel;
use std::thread;

// Create a rendezvous sync_channel with buffer size 0
let (sync_sender, receiver) = sync_channel(0);

thread::spawn(move || {
   println!("sending message...");
   sync_sender.send(1).unwrap();
   // Thread is now blocked until the message is received

   println!("...message received!");
});

let msg = receiver.recv().unwrap();
assert_eq!(1, msg);
```

Source: [`mpsc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpsc.rs#L709).
