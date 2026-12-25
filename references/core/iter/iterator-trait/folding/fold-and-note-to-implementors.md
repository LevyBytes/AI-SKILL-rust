# `Iterator`: `fold`

```rust
fn fold<B, F>(self, init: B, f: F) -> B
where
    Self: Sized,
    F: FnMut(B, Self::Item) -> B,
```

Provided. Stable since 1.0.0; const is nightly-only: `const_iter`.

Folds every element into an accumulator by applying an operation,
returning the final result.

`fold()` takes two arguments: an initial value, and a closure with two
arguments: an 'accumulator', and an element. The closure returns the value that
the accumulator should have for the next iteration.

The initial value is the value the accumulator will have on the first
call.

After applying this closure to every element of the iterator, `fold()`
returns the accumulator.

This operation is sometimes called 'reduce' or 'inject'.

Folding is useful whenever you have a collection of something, and want
to produce a single value from it.

Note: `fold()`, and similar methods that traverse the entire iterator,
might not terminate for infinite iterators, even on traits for which a
result is determinable in finite time.

Note: [`reduce()`](reduce.md) can be used to use the first element as the initial
value, if the accumulator type and item type is the same.

Note: `fold()` combines elements in a *left-associative* fashion. For associative
operators like `+`, the order the elements are combined in is not important, but for non-associative
operators like `-` the order will affect the final result.
For a *right-associative* version of `fold()`, see [`DoubleEndedIterator::rfold()`](../../double-ended-iterator-trait/rfold.md).

## Note to Implementors

Several of the other (forward) methods have default implementations in
terms of this one, so try to implement this explicitly if it can
do something better than the default `for` loop implementation.

In particular, try to have this call `fold()` on the internal parts
from which this iterator is composed.

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L2660).
