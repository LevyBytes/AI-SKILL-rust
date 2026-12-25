# `std::sync::mpsc::RecvError` struct

`std::sync::mpsc::RecvError`, also `std::sync::mpmc::RecvError`.

```rust
pub struct RecvError;
```

Stable since 1.0.0.

An error returned from the [`recv`](receiver-struct/recv.md) function on a [`Receiver`](receiver-struct/receiver-struct.md).

The [`recv`](receiver-struct/recv.md) operation can only fail if the sending half of a
[`channel`](channel-function.md) (or [`sync_channel`](sync-channel-function.md)) is disconnected, implying that no further
messages will ever be received.

## Trait implementations

```rust
impl StructuralPartialEq for RecvError
impl PartialEq for RecvError
impl Eq for RecvError
impl Clone for RecvError
impl Copy for RecvError
impl Debug for RecvError
impl Display for RecvError
impl Error for RecvError
impl From<RecvError> for TryRecvError
impl From<RecvError> for RecvTimeoutError
impl<T> From<RecvError> for TryRecvError<T>
impl<T> From<RecvError> for RecvTimeoutError<T>
```

Source: [`mpsc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpsc.rs#L425).
