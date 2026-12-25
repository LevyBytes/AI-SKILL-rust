# `mpsc::Sender`: `send`

```rust
pub fn send(&self, t: T) -> Result<(), SendError<T>>
```

`impl<T> Sender<T>`. Stable since 1.0.0.

Attempts to send a value on this channel, returning it back if it could
not be sent.

A successful send occurs when it is determined that the other end of
the channel has not hung up already. An unsuccessful send would be one
where the corresponding receiver has already been deallocated. Note
that a return value of [`Err`](../../../../core/result/result-enum/result-enum.md) means that the data will never be
received, but a return value of [`Ok`](../../../../core/result/result-enum/result-enum.md) does *not* mean that the data
will be received. It is possible for the corresponding receiver to
hang up immediately after this function returns [`Ok`](../../../../core/result/result-enum/result-enum.md).

This method will never block the caller in order to wait for space to
become available. (See [`std::sync`](../../blocking-guarantees.md#blocking-guarantees) for precise guarantees on blocking.)

## Examples

```rust
use std::sync::mpsc::channel;

let (tx, rx) = channel();

// This send is always successful
tx.send(1).unwrap();

// This send will fail because the receiver is gone
drop(rx);
assert_eq!(tx.send(1).unwrap_err().0, 1);
```

Source: [`mpsc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpsc.rs#L617).
