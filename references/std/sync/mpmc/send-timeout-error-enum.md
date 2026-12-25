# `std::sync::mpmc::SendTimeoutError` enum

```rust
pub enum SendTimeoutError<T> {
    Timeout(T),
    Disconnected(T),
}
```

`std::sync::mpmc::SendTimeoutError`. Nightly-only: `mpmc_channel`.

An error returned from the [`send_timeout`](sender-struct/send-timeout-and-send-deadline.md#send_timeout) method.

The error contains the message being sent so it can be recovered.

## Variants

**`Timeout`**: The message could not be sent because the channel is full and the operation timed out.

If this is a zero-capacity channel, then the error indicates that there was no receiver
available to receive the message and the operation timed out.

**`Disconnected`**: The message could not be sent because the channel is disconnected.

## Trait implementations

```rust
impl<T: PartialEq> StructuralPartialEq for SendTimeoutError<T>
impl<T: PartialEq> PartialEq for SendTimeoutError<T>
impl<T: Eq> Eq for SendTimeoutError<T>
impl<T: Clone> Clone for SendTimeoutError<T>
impl<T: Copy> Copy for SendTimeoutError<T>
impl<T> Debug for SendTimeoutError<T>
impl<T> Display for SendTimeoutError<T>
impl<T> Error for SendTimeoutError<T>
impl<T> From<SendError<T>> for SendTimeoutError<T>
```

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpmc/error.rs#L11).
