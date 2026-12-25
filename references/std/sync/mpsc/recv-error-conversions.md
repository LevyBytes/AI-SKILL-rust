# `RecvError`: conversion into `TryRecvError` and `RecvTimeoutError`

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

Source: [`mpsc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpsc.rs#L1240), [`oneshot.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/oneshot.rs).
