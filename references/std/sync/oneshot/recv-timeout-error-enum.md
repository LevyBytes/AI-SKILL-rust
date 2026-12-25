# `std::sync::oneshot::RecvTimeoutError` enum

```rust
pub enum RecvTimeoutError<T> {
    Timeout(Receiver<T>),
    Disconnected,
}
```

`std::sync::oneshot::RecvTimeoutError`. Nightly-only: `oneshot_channel`.

An error returned from the [`recv_timeout`](receiver-struct/recv-timeout-and-recv-deadline.md#recv_timeout) or
[`recv_deadline`](receiver-struct/recv-timeout-and-recv-deadline.md#recv_deadline) methods.

## Examples

Usage of this error is similar to [`TryRecvError`](try-recv-error-enum.md).

```rust
#![feature(oneshot_channel)]
use std::sync::oneshot::{self, RecvTimeoutError};
use std::thread;
use std::time::Duration;

let (sender, receiver) = oneshot::channel();

let send_failure = thread::spawn(move || {
    // Simulate a long computation that takes longer than our timeout.
    thread::sleep(Duration::from_millis(250));

    // This will likely fail to send because we drop the receiver in the main thread.
    sender.send("Goodbye!".to_string()).unwrap();
});

// Try to receive the message with a short timeout.
match receiver.recv_timeout(Duration::from_millis(10)) {
    Ok(msg) => println!("Received: {}", msg),
    Err(RecvTimeoutError::Timeout(rx)) => {
        println!("Timed out waiting for message!");

        // Note that you can reuse the receiver without dropping it.
        drop(rx);
    },
    Err(RecvTimeoutError::Disconnected) => println!("Sender dropped!"),
}

send_failure.join().unwrap_err();
```

## Variants

- **`Timeout`**: The [`Sender`](sender-struct.md) has not sent a message yet, but it might in the future (as it has not yet
  disconnected). This variant contains the [`Receiver`](receiver-struct/receiver-struct.md) that either
  [`recv_timeout`](receiver-struct/recv-timeout-and-recv-deadline.md#recv_timeout) or [`recv_deadline`](receiver-struct/recv-timeout-and-recv-deadline.md#recv_deadline) took
  ownership over.
- **`Disconnected`**: The corresponding [`Sender`](sender-struct.md) half of this channel has become disconnected, and there will
  never be any more data sent over the channel.

## `From<RecvError>` for `RecvTimeoutError<T>`

```rust
impl<T> From<RecvError> for RecvTimeoutError<T> {
    fn from(err: RecvError) -> RecvTimeoutError<T>;
}
```

Nightly-only: `oneshot_channel`.

Converts a `RecvError` into a `RecvTimeoutError`.

This conversion always returns `RecvTimeoutError::Disconnected`.

No data is allocated on the heap.

## Trait implementations

```rust
impl<T> Debug for RecvTimeoutError<T>
impl<T> Display for RecvTimeoutError<T>
impl<T> Error for RecvTimeoutError<T>
impl<T> From<RecvError> for RecvTimeoutError<T>
```

Source: [`oneshot.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/oneshot.rs#L389).
