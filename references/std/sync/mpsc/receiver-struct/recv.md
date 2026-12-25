# `mpsc::Receiver`: `recv`

```rust
pub fn recv(&self) -> Result<T, RecvError>
```

`impl<T> Receiver<T>`. Stable since 1.0.0.

Attempts to wait for a value on this receiver, returning an error if the
corresponding channel has hung up.

This function will always block the current thread if there is no data
available and it's possible for more data to be sent (at least one sender
still exists). Once a message is sent to the corresponding [`Sender`](../sender-struct/sender-struct.md)
(or [`SyncSender`](../sync-sender-struct/sync-sender-struct.md)), this receiver will wake up and return that
message.

[What happens when the `Sender` disconnects](../../mpmc/receiver-struct/recv.md); [`Sender`](../sender-struct/sender-struct.md).

## Examples

```rust
use std::sync::mpsc;
use std::thread;

let (send, recv) = mpsc::channel();
let handle = thread::spawn(move || {
    send.send(1u8).unwrap();
});

handle.join().unwrap();

assert_eq!(Ok(1), recv.recv());
```

Buffering behavior:

```rust
use std::sync::mpsc;
use std::thread;
use std::sync::mpsc::RecvError;

let (send, recv) = mpsc::channel();
let handle = thread::spawn(move || {
    send.send(1u8).unwrap();
    send.send(2).unwrap();
    send.send(3).unwrap();
    drop(send);
});

// wait for the thread to join so we ensure the sender is dropped
handle.join().unwrap();

assert_eq!(Ok(1), recv.recv());
assert_eq!(Ok(2), recv.recv());
assert_eq!(Ok(3), recv.recv());
assert_eq!(Err(RecvError), recv.recv());
```

Source: [`mpsc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpsc.rs#L889).
