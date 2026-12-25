# `AsyncIterator`: `poll_next`

```rust
fn poll_next(self: Pin<&mut Self>, cx: &mut Context<'_>) -> Poll<Option<Self::Item>>
```

Required. Nightly-only: `async_iterator`.

Attempts to pull out the next value of this async iterator, registering the
current task for wakeup if the value is not yet available, and returning
`None` if the async iterator is exhausted.

## Return value

There are several possible return values, each indicating a distinct
async iterator state:

- `Poll::Pending` means that this async iterator's next value is not ready
  yet. Implementations will ensure that the current task will be notified
  when the next value may be ready.

- `Poll::Ready(Some(val))` means that the async iterator has successfully
  produced a value, `val`, and may produce further values on subsequent
  `poll_next` calls.

- `Poll::Ready(None)` means that the async iterator has terminated, and
  `poll_next` should not be invoked again.

## Panics

Once an async iterator has finished (returned `Ready(None)` from `poll_next`), calling its
`poll_next` method again may panic, block forever, or cause other kinds of
problems; the `AsyncIterator` trait places no requirements on the effects of
such a call. However, as the `poll_next` method is not marked `unsafe`,
Rust's usual rules apply: calls must never cause undefined behavior
(memory corruption, incorrect use of `unsafe` functions, or the like),
regardless of the async iterator's state.

Source: [`async_iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/async_iter/async_iter.rs#L51).
