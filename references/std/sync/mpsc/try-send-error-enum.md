# `std::sync::mpsc::TrySendError` enum

```rust
pub enum TrySendError<T> {
    Full(T),
    Disconnected(T),
}
```

`std::sync::mpsc::TrySendError`, also `std::sync::mpmc::TrySendError`. Stable since 1.0.0.

This enumeration is the list of the possible error outcomes for the
[`try_send`](sync-sender-struct/try-send.md) method.

## Variants

**`Full`**: The data could not be sent on the [`sync_channel`](sync-channel-function.md) because it would require that
the callee block to send the data.

If this is a buffered channel, then the buffer is full at this time. If
this is not a buffered channel, then there is no [`Receiver`](receiver-struct/receiver-struct.md) available to
acquire the data.

**`Disconnected`**: This [`sync_channel`](sync-channel-function.md)'s receiving half has disconnected, so the data could not be
sent. The data is returned back to the callee in this case.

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
impl<T: PartialEq> StructuralPartialEq for TrySendError<T>
impl<T: PartialEq> PartialEq for TrySendError<T>
impl<T: Eq> Eq for TrySendError<T>
impl<T: Clone> Clone for TrySendError<T>
impl<T: Copy> Copy for TrySendError<T>
impl<T> Debug for TrySendError<T>
impl<T> Display for TrySendError<T>
impl<T> Error for TrySendError<T>
impl<T> From<SendError<T>> for TrySendError<T>
```

Source: [`mpsc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpsc.rs#L470).
