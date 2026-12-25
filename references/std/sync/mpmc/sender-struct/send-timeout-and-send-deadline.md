# `mpmc::Sender`: `send_timeout` and `send_deadline`

## `send_timeout`

```rust
pub fn send_timeout(&self, msg: T, timeout: Duration) -> Result<(), SendTimeoutError<T>>
```

`impl<T> Sender<T>`. Nightly-only: `mpmc_channel`.

Waits for a message to be sent into the channel, but only for a limited time.

If the channel is full and not disconnected, this call will block until the send operation
can proceed or the operation times out. If the channel becomes disconnected, this call will
wake up and return an error. The returned error contains the original message.

If called on a zero-capacity channel, this method will wait for a receive operation to
appear on the other side of the channel.

### Examples

```rust
#![feature(mpmc_channel)]

use std::sync::mpmc::channel;
use std::time::Duration;

let (tx, rx) = channel();

tx.send_timeout(1, Duration::from_millis(400)).unwrap();
```

## `send_deadline`

```rust
pub fn send_deadline(&self, msg: T, deadline: Instant) -> Result<(), SendTimeoutError<T>>
```

`impl<T> Sender<T>`. Nightly-only: `mpmc_channel`.

Waits for a message to be sent into the channel, but only until a given deadline.

If the channel is full and not disconnected, this call will block until the send operation
can proceed or the operation times out. If the channel becomes disconnected, this call will
wake up and return an error. The returned error contains the original message.

If called on a zero-capacity channel, this method will wait for a receive operation to
appear on the other side of the channel.

### Examples

```rust
#![feature(mpmc_channel)]

use std::sync::mpmc::channel;
use std::time::{Duration, Instant};

let (tx, rx) = channel();

let t = Instant::now() + Duration::from_millis(400);
tx.send_deadline(1, t).unwrap();
```

Source: [`mpmc`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpmc/mod.rs#L437).
