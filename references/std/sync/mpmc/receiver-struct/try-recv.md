# `mpmc::Receiver`: `try_recv`

```rust
pub fn try_recv(&self) -> Result<T, TryRecvError>
```

`impl<T> Receiver<T>`. Nightly-only: `mpmc_channel`.

Attempts to receive a message from the channel without blocking.

This method will never block the caller in order to wait for data to
become available. Instead, this will always return immediately with a
possible option of pending data on the channel. (See [`std::sync`](../../blocking-guarantees.md#blocking-guarantees) for precise
guarantees on blocking.)

If called on a zero-capacity channel, this method will receive a message only if there
happens to be a send operation on the other side of the channel at the same time.

This is useful for a flavor of "optimistic check" before deciding to
block on a receiver.

Compared with [`recv`](recv.md), this function has two failure cases instead of one
(one for disconnection, one for an empty buffer).

## Examples

```rust
#![feature(mpmc_channel)]

use std::sync::mpmc::{Receiver, channel};

let (_, receiver): (_, Receiver<i32>) = channel();

assert!(receiver.try_recv().is_err());
```

Source: [`mpmc`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpmc/mod.rs#L956).
