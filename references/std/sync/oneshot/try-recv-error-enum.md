# `std::sync::oneshot::TryRecvError` enum

```rust
pub enum TryRecvError<T> {
    Empty(Receiver<T>),
    Disconnected,
}
```

`std::sync::oneshot::TryRecvError`. Nightly-only: `oneshot_channel`.

An error returned from the [`try_recv`](receiver-struct/try-recv.md) method.

See the documentation for [`try_recv`](receiver-struct/try-recv.md) for more information on how to use this error.

## Variants

- **`Empty`**: The [`Sender`](sender-struct.md) has not sent a message yet, but it might in the future (as it has not yet
  disconnected). This variant contains the [`Receiver`](receiver-struct/receiver-struct.md) that [`try_recv`](receiver-struct/try-recv.md)
  took ownership over.
- **`Disconnected`**: The corresponding [`Sender`](sender-struct.md) half of this channel has become disconnected, and there will
  never be any more data sent over the channel.

## `From<RecvError>` for `TryRecvError<T>`

```rust
impl<T> From<RecvError> for TryRecvError<T> {
    fn from(err: RecvError) -> TryRecvError<T>;
}
```

Nightly-only: `oneshot_channel`.

Converts a `RecvError` into a `TryRecvError`.

This conversion always returns `TryRecvError::Disconnected`.

No data is allocated on the heap.

## Trait implementations

```rust
impl<T> Debug for TryRecvError<T>
impl<T> Display for TryRecvError<T>
impl<T> Error for TryRecvError<T>
impl<T> From<RecvError> for TryRecvError<T>
```

Source: [`oneshot.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/oneshot.rs#L341).
