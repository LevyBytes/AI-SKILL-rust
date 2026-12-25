# `Poll`: `map`

```rust
pub fn map<U, F>(self, f: F) -> Poll<U>
where
    F: FnOnce(T) -> U,
```

`impl<T> Poll<T>`. Stable since 1.36.0.

Maps a `Poll<T>` to `Poll<U>` by applying a function to a contained value.

## Examples

Converts a [`Poll<String>`](../../../alloc/string/string-struct/string-struct.md) into a [`Poll<usize>`](../../primitive-types/integer-types/unsigned-types.md), consuming
the original:

```rust
# use core::task::Poll;
let poll_some_string = Poll::Ready(String::from("Hello, World!"));
// `Poll::map` takes self *by value*, consuming `poll_some_string`
let poll_some_len = poll_some_string.map(|s| s.len());

assert_eq!(poll_some_len, Poll::Ready(13));
```

Source: [`poll.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/task/poll.rs#L48).
