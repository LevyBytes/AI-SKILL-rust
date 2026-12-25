# `AsyncIterator`: `size_hint`

```rust
fn size_hint(&self) -> (usize, Option<usize>)
```

Provided. Nightly-only: `async_iterator`.

Returns the bounds on the remaining length of the async iterator.

Specifically, `size_hint()` returns a tuple where the first element
is the lower bound, and the second element is the upper bound.

The second half of the tuple that is returned is an [`Option<usize>`](../../option/option-enum/option-enum.md).
A [`None`](../../option/option-enum/option-enum.md) here means that either there is no known upper bound, or the
upper bound is larger than [`usize`](../../primitive-types/integer-types/unsigned-types.md).

## Implementation notes

It is not enforced that an async iterator implementation yields the declared
number of elements. A buggy async iterator may yield less than the lower bound
or more than the upper bound of elements.

`size_hint()` is primarily intended to be used for optimizations such as
reserving space for the elements of the async iterator, but must not be
trusted to e.g., omit bounds checks in unsafe code. An incorrect
implementation of `size_hint()` should not lead to memory safety
violations.

That said, the implementation should provide a correct estimation,
because otherwise it would be a violation of the trait's protocol.

The default implementation returns [`(0, None)`](../../option/option-enum/option-enum.md) which is correct for any
async iterator.

Source: [`async_iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/async_iter/async_iter.rs#L80).
