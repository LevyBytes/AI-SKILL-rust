# `std::sync::mpsc::sync_channel` function

```rust
#[must_use]
pub fn sync_channel<T>(bound: usize) -> (SyncSender<T>, Receiver<T>)
```

`std::sync::mpsc::sync_channel`. Stable since 1.0.0.

Creates a new synchronous, bounded channel.

All data sent on the [`SyncSender`](sync-sender-struct/sync-sender-struct.md) will become available on the [`Receiver`](receiver-struct/receiver-struct.md)
in the same order as it was sent. Like asynchronous [`channel`](channel-function.md)s, the
[`Receiver`](receiver-struct/receiver-struct.md) will block until a message becomes available. `sync_channel`
differs greatly in the semantics of the sender, however.

This channel has an internal buffer on which messages will be queued.
`bound` specifies the buffer size. When the internal buffer becomes full,
future sends will *block* waiting for the buffer to open up. Note that a
buffer size of 0 is valid, in which case this becomes "rendezvous channel"
where each [`send`](sync-sender-struct/send.md) will not return until a [`recv`](receiver-struct/recv.md) is paired with it.

The [`SyncSender`](sync-sender-struct/sync-sender-struct.md) can be cloned to [`send`](sync-sender-struct/send.md) to the same channel multiple
times, but only one [`Receiver`](receiver-struct/receiver-struct.md) is supported.

Like asynchronous channels, if the [`Receiver`](receiver-struct/receiver-struct.md) is disconnected while trying
to [`send`](sync-sender-struct/send.md) with the [`SyncSender`](sync-sender-struct/sync-sender-struct.md), the [`send`](sync-sender-struct/send.md) method will return a
[`SendError`](send-error-struct.md). Similarly, If the [`SyncSender`](sync-sender-struct/sync-sender-struct.md) is disconnected while trying
to [`recv`](receiver-struct/recv.md), the [`recv`](receiver-struct/recv.md) method will return a [`RecvError`](recv-error-struct.md).

## Examples

```rust
use std::sync::mpsc::sync_channel;
use std::thread;

let (sender, receiver) = sync_channel(1);

// this returns immediately
sender.send(1).unwrap();

thread::spawn(move || {
    // this will block until the previous message has been received
    sender.send(2).unwrap();
});

assert_eq!(receiver.recv().unwrap(), 1);
assert_eq!(receiver.recv().unwrap(), 2);
```

Source: [`mpsc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpsc.rs#L576).
