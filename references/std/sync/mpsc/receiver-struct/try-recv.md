# `mpsc::Receiver`: `try_recv`

```rust
pub fn try_recv(&self) -> Result<T, TryRecvError>
```

`impl<T> Receiver<T>`. Stable since 1.0.0.

Attempts to return a pending value on this receiver without blocking.

This method will never block the caller in order to wait for data to
become available. Instead, this will always return immediately with a
possible option of pending data on the channel. (See [`std::sync`](../../blocking-guarantees.md#blocking-guarantees) for
precise guarantees on blocking.)

This is useful for a flavor of "optimistic check" before deciding to
block on a receiver.

Compared with [`recv`](recv.md), this function has two failure cases instead of one
(one for disconnection, one for an empty buffer).

## Examples

```rust
use std::sync::mpsc::{Receiver, channel};

let (_, receiver): (_, Receiver<i32>) = channel();

assert!(receiver.try_recv().is_err());
```

Source: [`mpsc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpsc.rs#L830).
