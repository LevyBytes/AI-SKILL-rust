# `std::sync::mpsc::RecvTimeoutError` enum

```rust
pub enum RecvTimeoutError {
    Timeout,
    Disconnected,
}
```

`std::sync::mpsc::RecvTimeoutError`, also `std::sync::mpmc::RecvTimeoutError`. Stable since 1.12.0.

This enumeration is the list of possible errors that made [`recv_timeout`](receiver-struct/recv-timeout.md)
unable to return data when called. This can occur with both a [`channel`](channel-function.md) and
a [`sync_channel`](sync-channel-function.md).

## Variants

- **`Timeout`**: This **channel** is currently empty, but the **Sender**(s) have not yet
  disconnected, so data may yet become available.
- **`Disconnected`**: The **channel**'s sending half has become disconnected, and there will
  never be any more data received on it.

## `From<RecvError>` for `RecvTimeoutError`

```rust
impl From<RecvError> for RecvTimeoutError {
    fn from(err: RecvError) -> RecvTimeoutError;
}
```

Stable since 1.24.0.

Converts a `RecvError` into a `RecvTimeoutError`.

This conversion always returns `RecvTimeoutError::Disconnected`.

No data is allocated on the heap.

## Trait implementations

```rust
impl StructuralPartialEq for RecvTimeoutError
impl PartialEq for RecvTimeoutError
impl Eq for RecvTimeoutError
impl Clone for RecvTimeoutError
impl Copy for RecvTimeoutError
impl Debug for RecvTimeoutError
impl Display for RecvTimeoutError
impl Error for RecvTimeoutError
impl From<RecvError> for RecvTimeoutError
```

Source: [`mpsc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpsc.rs#L453).
