# `mpsc::Receiver`: `recv_deadline`

```rust
pub fn recv_deadline(&self, deadline: Instant) -> Result<T, RecvTimeoutError>
```

`impl<T> Receiver<T>`. Nightly-only: `deadline_api`.

Attempts to wait for a value on this receiver, returning an error if the
corresponding channel has hung up, or if `deadline` is reached.

This function will always block the current thread if there is no data
available and it's possible for more data to be sent. Once a message is
sent to the corresponding [`Sender`](../sender-struct/sender-struct.md) (or [`SyncSender`](../sync-sender-struct/sync-sender-struct.md)), then this
receiver will wake up and return that message.

[What happens when the `Sender` disconnects](../../mpmc/receiver-struct/recv.md); [`Sender`](../sender-struct/sender-struct.md).

## Examples

Successfully receiving value before reaching deadline:

```rust,no_run
#![feature(deadline_api)]
use std::thread;
use std::time::{Duration, Instant};
use std::sync::mpsc;

let (send, recv) = mpsc::channel();

thread::spawn(move || {
    send.send('a').unwrap();
});

assert_eq!(
    recv.recv_deadline(Instant::now() + Duration::from_millis(400)),
    Ok('a')
);
```

Receiving an error upon reaching deadline:

```rust,no_run
#![feature(deadline_api)]
use std::thread;
use std::time::{Duration, Instant};
use std::sync::mpsc;

let (send, recv) = mpsc::channel();

thread::spawn(move || {
    thread::sleep(Duration::from_millis(800));
    send.send('a').unwrap();
});

assert_eq!(
    recv.recv_deadline(Instant::now() + Duration::from_millis(400)),
    Err(mpsc::RecvTimeoutError::Timeout)
);
```

Source: [`mpsc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpsc.rs#L1010).
