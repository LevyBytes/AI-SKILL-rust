# `Poll`: `map_ok` for a `Result` and for an optional `Result`

## `map_ok`

```rust
pub fn map_ok<U, F>(self, f: F) -> Poll<Result<U, E>>
where
    F: FnOnce(T) -> U,
```

`impl<T, E> Poll<Result<T, E>>`. Stable since 1.36.0.

Maps a `Poll<Result<T, E>>` to `Poll<Result<U, E>>` by applying a
function to a contained `Poll::Ready(Ok)` value, leaving all other
variants untouched.

This function can be used to compose the results of two functions.

### Examples

```rust
# use core::task::Poll;
let res: Poll<Result<u8, _>> = Poll::Ready("12".parse());
let squared = res.map_ok(|n| n * n);
assert_eq!(squared, Poll::Ready(Ok(144)));
```

## `map_ok` for `Poll<Option<Result<T, E>>>`

```rust
pub fn map_ok<U, F>(self, f: F) -> Poll<Option<Result<U, E>>>
where
    F: FnOnce(T) -> U,
```

`impl<T, E> Poll<Option<Result<T, E>>>`. Stable since 1.51.0.

Maps a `Poll<Option<Result<T, E>>>` to `Poll<Option<Result<U, E>>>` by
applying a function to a contained `Poll::Ready(Some(Ok))` value,
leaving all other variants untouched.

This function can be used to compose the results of two functions.

### Examples

```rust
# use core::task::Poll;
let res: Poll<Option<Result<u8, _>>> = Poll::Ready(Some("12".parse()));
let squared = res.map_ok(|n| n * n);
assert_eq!(squared, Poll::Ready(Some(Ok(144))));
```

Source: [`poll.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/task/poll.rs#L116).
