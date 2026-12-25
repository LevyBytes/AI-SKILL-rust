# `Iterator`: `try_fold`

```rust
fn try_fold<B, F, R>(&mut self, init: B, f: F) -> R
where
    Self: Sized,
    F: FnMut(B, Self::Item) -> R,
    R: Try<Output = B>,
```

Provided. Stable since 1.27.0; const is nightly-only: `const_iter`.

An iterator method that applies a function as long as it returns
successfully, producing a single, final value.

`try_fold()` takes two arguments: an initial value, and a closure with
two arguments: an 'accumulator', and an element. The closure either
returns successfully, with the value that the accumulator should have
for the next iteration, or it returns failure, with an error value that
is propagated back to the caller immediately (short-circuiting).

The initial value is the value the accumulator will have on the first
call. If applying the closure succeeded against every element of the
iterator, `try_fold()` returns the final accumulator as success.

Folding is useful whenever you have a collection of something, and want
to produce a single value from it.

## Note to Implementors

Several of the other (forward) methods have default implementations in
terms of this one, so try to implement this explicitly if it can
do something better than the default `for` loop implementation.

In particular, try to have this call `try_fold()` on the internal parts
from which this iterator is composed. If multiple calls are needed,
the `?` operator may be convenient for chaining the accumulator value
along, but beware any invariants that need to be upheld before those
early returns. This is a `&mut self` method, so iteration needs to be
resumable after hitting an error here.

## Examples

Basic usage:

```rust
let a = [1, 2, 3];

// the checked sum of all of the elements of the array
let sum = a.into_iter().try_fold(0i8, |acc, x| acc.checked_add(x));

assert_eq!(sum, Some(6));
```

Short-circuiting:

```rust
let a = [10, 20, 30, 100, 40, 50];
let mut iter = a.into_iter();

// This sum overflows when adding the 100 element
let sum = iter.try_fold(0i8, |acc, x| acc.checked_add(x));
assert_eq!(sum, None);

// Because it short-circuited, the remaining elements are still
// available through the iterator.
assert_eq!(iter.len(), 2);
assert_eq!(iter.next(), Some(40));
```

While you cannot `break` from a closure, the [`ControlFlow`](../../../ops/early-return/control-flow-enum/control-flow-enum.md) type allows
a similar idea:

```rust
use std::ops::ControlFlow;

let triangular = (1..30).try_fold(0_i8, |prev, x| {
    if let Some(next) = prev.checked_add(x) {
        ControlFlow::Continue(next)
    } else {
        ControlFlow::Break(prev)
    }
});
assert_eq!(triangular, ControlFlow::Break(120));

let triangular = (1..30).try_fold(0_u64, |prev, x| {
    if let Some(next) = prev.checked_add(x) {
        ControlFlow::Continue(next)
    } else {
        ControlFlow::Break(prev)
    }
});
assert_eq!(triangular, ControlFlow::Continue(435));
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L2482).
