# `mpsc::Receiver`: `recv_timeout`

```rust
pub fn recv_timeout(&self, timeout: Duration) -> Result<T, RecvTimeoutError>
```

`impl<T> Receiver<T>`. Stable since 1.12.0.

Attempts to wait for a value on this receiver, returning an error if the
corresponding channel has hung up, or if it waits more than `timeout`.

This function will always block the current thread if there is no data
available and it's possible for more data to be sent (at least one sender
still exists). Once a message is sent to the corresponding [`Sender`](../sender-struct/sender-struct.md)
(or [`SyncSender`](../sync-sender-struct/sync-sender-struct.md)), this receiver will wake up and return that
message.

[What happens when the `Sender` disconnects](../../mpmc/receiver-struct/recv.md); [`Sender`](../sender-struct/sender-struct.md).

## Examples

Successfully receiving value before encountering timeout:

```rust,no_run
use std::thread;
use std::time::Duration;
use std::sync::mpsc;

let (send, recv) = mpsc::channel();

thread::spawn(move || {
    send.send('a').unwrap();
});

assert_eq!(
    recv.recv_timeout(Duration::from_millis(400)),
    Ok('a')
);
```

Receiving an error upon reaching timeout:

```rust,no_run
use std::thread;
use std::time::Duration;
use std::sync::mpsc;

let (send, recv) = mpsc::channel();

thread::spawn(move || {
    thread::sleep(Duration::from_millis(800));
    send.send('a').unwrap();
});

assert_eq!(
    recv.recv_timeout(Duration::from_millis(400)),
    Err(mpsc::RecvTimeoutError::Timeout)
);
```

Source: [`mpsc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpsc.rs#L949).
