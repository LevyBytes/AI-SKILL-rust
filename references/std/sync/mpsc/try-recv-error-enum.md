# `std::sync::mpsc::TryRecvError` enum

```rust
pub enum TryRecvError {
    Empty,
    Disconnected,
}
```

`std::sync::mpsc::TryRecvError`, also `std::sync::mpmc::TryRecvError`. Stable since 1.0.0.

This enumeration is the list of the possible reasons that [`try_recv`](receiver-struct/try-recv.md) could
not return data when called. This can occur with both a [`channel`](channel-function.md) and
a [`sync_channel`](sync-channel-function.md).

## Variants

- **`Empty`**: This **channel** is currently empty, but the **Sender**(s) have not yet
  disconnected, so data may yet become available.
- **`Disconnected`**: The **channel**'s sending half has become disconnected, and there will
  never be any more data received on it.

## `From<RecvError>` for `TryRecvError`

```rust
impl From<RecvError> for TryRecvError {
    fn from(err: RecvError) -> TryRecvError;
}
```

Stable since 1.24.0.

Converts a `RecvError` into a `TryRecvError`.

This conversion always returns `TryRecvError::Disconnected`.

No data is allocated on the heap.

## Trait implementations

```rust
impl StructuralPartialEq for TryRecvError
impl PartialEq for TryRecvError
impl Eq for TryRecvError
impl Clone for TryRecvError
impl Copy for TryRecvError
impl Debug for TryRecvError
impl Display for TryRecvError
impl Error for TryRecvError
impl From<RecvError> for TryRecvError
```

Source: [`mpsc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpsc.rs#L434).
