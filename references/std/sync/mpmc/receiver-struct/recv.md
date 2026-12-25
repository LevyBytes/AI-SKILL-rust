# `mpmc::Receiver`: `recv`

```rust
pub fn recv(&self) -> Result<T, RecvError>
```

`impl<T> Receiver<T>`. Nightly-only: `mpmc_channel`.

Attempts to wait for a value on this receiver, returning an error if the
corresponding channel has hung up.

This function will always block the current thread if there is no data
available and it's possible for more data to be sent (at least one sender
still exists). Once a message is sent to the corresponding [`Sender`](../sender-struct/sender-struct.md),
this receiver will wake up and return that message.

If the corresponding [`Sender`](../sender-struct/sender-struct.md) has disconnected, or it disconnects while
this call is blocking, this call will wake up and return [`Err`](../../../../core/result/result-enum/result-enum.md) to
indicate that no more messages can ever be received on this channel.
However, since channels are buffered, messages sent before the disconnect
will still be properly received.

## Examples

```rust
#![feature(mpmc_channel)]

use std::sync::mpmc;
use std::thread;

let (send, recv) = mpmc::channel();
let handle = thread::spawn(move || {
    send.send(1u8).unwrap();
});

handle.join().unwrap();

assert_eq!(Ok(1), recv.recv());
```

Buffering behavior:

```rust
#![feature(mpmc_channel)]

use std::sync::mpmc;
use std::thread;
use std::sync::mpmc::RecvError;

let (send, recv) = mpmc::channel();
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

Source: [`mpmc`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpmc/mod.rs#L1022).
