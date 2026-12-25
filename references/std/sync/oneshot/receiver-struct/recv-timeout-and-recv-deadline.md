# `oneshot::Receiver`: `recv_timeout` and `recv_deadline`

## `recv_timeout`

```rust
pub fn recv_timeout(self, timeout: Duration) -> Result<T, RecvTimeoutError<T>>
```

`impl<T> Receiver<T>`. Nightly-only: `oneshot_channel`.

Attempts to wait for a value on this receiver, returning an error if the corresponding
[`Sender`](../sender-struct.md) half of this channel has been dropped, or if it waits more than `timeout`.

### Examples

```rust
#![feature(oneshot_channel)]
use std::sync::oneshot;
use std::thread;
use std::time::Duration;

let (sender, receiver) = oneshot::channel();

thread::spawn(move || {
    thread::sleep(Duration::from_millis(500));
    sender.send("Success!").unwrap();
});

// Wait up to 1 second for the message
match receiver.recv_timeout(Duration::from_secs(1)) {
    Ok(msg) => println!("Received: {}", msg),
    Err(oneshot::RecvTimeoutError::Timeout(_)) => println!("Timed out!"),
    Err(oneshot::RecvTimeoutError::Disconnected) => println!("Sender dropped!"),
}
```

## `recv_deadline`

```rust
pub fn recv_deadline(self, deadline: Instant) -> Result<T, RecvTimeoutError<T>>
```

`impl<T> Receiver<T>`. Nightly-only: `oneshot_channel`.

Attempts to wait for a value on this receiver, returning an error if the corresponding
[`Sender`](../sender-struct.md) half of this channel has been dropped, or if `deadline` is reached.

### Examples

```rust
#![feature(oneshot_channel)]
use std::sync::oneshot;
use std::thread;
use std::time::{Duration, Instant};

let (sender, receiver) = oneshot::channel();

thread::spawn(move || {
    thread::sleep(Duration::from_millis(100));
    sender.send("Just in time!").unwrap();
});

let deadline = Instant::now() + Duration::from_millis(500);
match receiver.recv_deadline(deadline) {
    Ok(msg) => println!("Received: {}", msg),
    Err(oneshot::RecvTimeoutError::Timeout(_)) => println!("Missed deadline!"),
    Err(oneshot::RecvTimeoutError::Disconnected) => println!("Sender dropped!"),
}
```

Source: [`oneshot.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/oneshot.rs#L283).
