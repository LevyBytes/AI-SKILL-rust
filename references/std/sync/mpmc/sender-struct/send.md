# `mpmc::Sender`: `send`

```rust
pub fn send(&self, msg: T) -> Result<(), SendError<T>>
```

`impl<T> Sender<T>`. Nightly-only: `mpmc_channel`.

Attempts to send a value on this channel, returning it back if it could
not be sent.

A successful send occurs when it is determined that the other end of
the channel has not hung up already. An unsuccessful send would be one
where the corresponding receiver has already been deallocated. Note
that a return value of [`Err`](../../../../core/result/result-enum/result-enum.md) means that the data will never be
received, but a return value of [`Ok`](../../../../core/result/result-enum/result-enum.md) does *not* mean that the data
will be received. It is possible for the corresponding receiver to
hang up immediately after this function returns [`Ok`](../../../../core/result/result-enum/result-enum.md). However, if
the channel is zero-capacity, it acts as a rendezvous channel and a
return value of [`Ok`](../../../../core/result/result-enum/result-enum.md) means that the data has been received.

If the channel is full and not disconnected, this call will block until
the send operation can proceed. If the channel becomes disconnected,
this call will wake up and return an error. The returned error contains
the original message.

If called on a zero-capacity channel, this method will wait for a receive
operation to appear on the other side of the channel.

If called on an unbounded channel, this method will never block in order to wait for space to
become available. (See [`std::sync`](../../blocking-guarantees.md#blocking-guarantees) for precise guarantees on blocking.)

## Examples

```rust
#![feature(mpmc_channel)]

use std::sync::mpmc::channel;

let (tx, rx) = channel();

// This send is always successful
tx.send(1).unwrap();

// This send will fail because the receiver is gone
drop(rx);
assert!(tx.send(1).is_err());
```

Source: [`mpmc`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpmc/mod.rs#L401).
