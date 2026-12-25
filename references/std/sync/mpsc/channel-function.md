# `std::sync::mpsc::channel` function

```rust
#[must_use]
pub fn channel<T>() -> (Sender<T>, Receiver<T>)
```

`std::sync::mpsc::channel`. Stable since 1.0.0.

Creates a new asynchronous channel, returning the sender/receiver halves.

All data sent on the [`Sender`](sender-struct/sender-struct.md) will become available on the [`Receiver`](receiver-struct/receiver-struct.md) in
the same order as it was sent, and no [`send`](sender-struct/send.md) will block the calling thread
(this channel has an "infinite buffer", unlike [`sync_channel`](sync-channel-function.md), which will
block after its buffer limit is reached). [`recv`](receiver-struct/recv.md) will block until a message
is available while there is at least one [`Sender`](sender-struct/sender-struct.md) alive (including clones).

The [`Sender`](sender-struct/sender-struct.md) can be cloned to [`send`](sender-struct/send.md) to the same channel multiple times, but
only one [`Receiver`](receiver-struct/receiver-struct.md) is supported.

If the [`Receiver`](receiver-struct/receiver-struct.md) is disconnected while trying to [`send`](sender-struct/send.md) with the
[`Sender`](sender-struct/sender-struct.md), the [`send`](sender-struct/send.md) method will return a [`SendError`](send-error-struct.md). Similarly, if the
[`Sender`](sender-struct/sender-struct.md) is disconnected while trying to [`recv`](receiver-struct/recv.md), the [`recv`](receiver-struct/recv.md) method will
return a [`RecvError`](recv-error-struct.md).

## Examples

```rust
use std::sync::mpsc::channel;
use std::thread;

let (sender, receiver) = channel();

// Spawn off an expensive computation
thread::spawn(move || {
#   fn expensive_computation() {}
    sender.send(expensive_computation()).unwrap();
});

// Do some useful work for a while

// Let's see what that answer was
println!("{:?}", receiver.recv().unwrap());
```

Source: [`mpsc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpsc.rs#L526).
