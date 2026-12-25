# `Poll`: `is_ready` and `is_pending`

## `is_ready`

```rust
pub const fn is_ready(&self) -> bool
```

`impl<T> Poll<T>`. Stable since 1.36.0; const since 1.49.0.

Returns `true` if the poll is a [`Poll::Ready`](poll-enum.md) value.

### Examples

```rust
# use core::task::Poll;
let x: Poll<u32> = Poll::Ready(2);
assert_eq!(x.is_ready(), true);

let x: Poll<u32> = Poll::Pending;
assert_eq!(x.is_ready(), false);
```

## `is_pending`

```rust
pub const fn is_pending(&self) -> bool
```

`impl<T> Poll<T>`. Stable since 1.36.0; const since 1.49.0.

Returns `true` if the poll is a [`Pending`](poll-enum.md) value.

### Examples

```rust
# use core::task::Poll;
let x: Poll<u32> = Poll::Ready(2);
assert_eq!(x.is_pending(), false);

let x: Poll<u32> = Poll::Pending;
assert_eq!(x.is_pending(), true);
```

Source: [`poll.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/task/poll.rs#L73).
