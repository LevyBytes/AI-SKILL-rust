# `std::sync::mpsc::SendError` struct

```rust
pub struct SendError<T>(pub T);
```

`std::sync::mpsc::SendError`, also `std::sync::mpmc::SendError`. Stable since 1.0.0.

An error returned from the [`Sender::send`](sender-struct/send.md) or [`SyncSender::send`](sync-sender-struct/send.md)
function on **channel**s.

A **send** operation can only fail if the receiving end of a channel is
disconnected, implying that the data could never be received. The error
contains the data being sent as a payload so it can be recovered.

## `From<SendError<T>>` for `TrySendError<T>`

```rust
impl<T> From<SendError<T>> for TrySendError<T> {
    fn from(err: SendError<T>) -> TrySendError<T>;
}
```

Stable since 1.24.0.

Converts a `SendError<T>` into a `TrySendError<T>`.

This conversion always returns a `TrySendError::Disconnected` containing the data in the `SendError<T>`.

No data is allocated on the heap.

## Trait implementations

```rust
impl<T> From<SendError<T>> for SendTimeoutError<T>
impl<T: PartialEq> StructuralPartialEq for SendError<T>
impl<T: PartialEq> PartialEq for SendError<T>
impl<T: Eq> Eq for SendError<T>
impl<T: Clone> Clone for SendError<T>
impl<T: Copy> Copy for SendError<T>
impl<T> Debug for SendError<T>
impl<T> Display for SendError<T>
impl<T> Error for SendError<T>
impl<T> From<SendError<T>> for TrySendError<T>
```

Source: [`mpsc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpsc.rs#L414).
