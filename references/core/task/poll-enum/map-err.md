# `Poll`: `map_err` for a `Result` and for an optional `Result`

## `map_err`

```rust
pub fn map_err<U, F>(self, f: F) -> Poll<Result<T, U>>
where
    F: FnOnce(E) -> U,
```

`impl<T, E> Poll<Result<T, E>>`. Stable since 1.36.0.

Maps a `Poll::Ready<Result<T, E>>` to `Poll::Ready<Result<T, U>>` by
applying a function to a contained `Poll::Ready(Err)` value, leaving all other
variants untouched.

This function can be used to pass through a successful result while handling
an error.

### Examples

```rust
# use core::task::Poll;
let res: Poll<Result<u8, _>> = Poll::Ready("oops".parse());
let res = res.map_err(|_| 0_u8);
assert_eq!(res, Poll::Ready(Err(0)));
```

## `map_err` for `Poll<Option<Result<T, E>>>`

```rust
pub fn map_err<U, F>(self, f: F) -> Poll<Option<Result<T, U>>>
where
    F: FnOnce(E) -> U,
```

`impl<T, E> Poll<Option<Result<T, E>>>`. Stable since 1.51.0.

Maps a `Poll::Ready<Option<Result<T, E>>>` to
`Poll::Ready<Option<Result<T, F>>>` by applying a function to a
contained `Poll::Ready(Some(Err))` value, leaving all other variants
untouched.

This function can be used to pass through a successful result while handling
an error.

### Examples

```rust
# use core::task::Poll;
let res: Poll<Option<Result<u8, _>>> = Poll::Ready(Some("oops".parse()));
let res = res.map_err(|_| 0_u8);
assert_eq!(res, Poll::Ready(Some(Err(0))));
```

Source: [`poll.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/task/poll.rs#L144).
