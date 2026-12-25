# `mpmc::Sender`: `try_send`

```rust
pub fn try_send(&self, msg: T) -> Result<(), TrySendError<T>>
```

`impl<T> Sender<T>`. Nightly-only: `mpmc_channel`.

Attempts to send a message into the channel without blocking.

This method will either send a message into the channel immediately or return an error if
the channel is full or disconnected. The returned error contains the original message.

If called on a zero-capacity channel, this method will send the message only if there
happens to be a receive operation on the other side of the channel at the same time.

## Examples

```rust
#![feature(mpmc_channel)]

use std::sync::mpmc::{channel, Receiver, Sender};

let (sender, _receiver): (Sender<i32>, Receiver<i32>) = channel();

assert!(sender.try_send(1).is_ok());
```

Source: [`mpmc`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpmc/mod.rs#L350).
