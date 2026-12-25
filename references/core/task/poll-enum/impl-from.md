# `Poll` implementations of `From`

```rust
impl<T> From<T> for Poll<T> {
    fn from(t: T) -> Poll<T>;
}
```

Stable since 1.36.0; const is nightly-only: `const_convert`.

Moves the value into a [`Poll::Ready`](poll-enum.md) to make a `Poll<T>`.

## Example

```rust
# use core::task::Poll;
assert_eq!(Poll::from(true), Poll::Ready(true));
```

Source: [`poll.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/task/poll.rs#L218).
