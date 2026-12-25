# `Iterator`: `step_by`

```rust
fn step_by(self, step: usize) -> StepBy<Self>
where
    Self: Sized,
```

Provided. Stable since 1.28.0.

Creates an iterator starting at the same point, but stepping by
the given amount at each iteration.

Note 1: The first element of the iterator will always be returned,
regardless of the step given.

Note 2: The time at which ignored elements are pulled is not fixed.
`StepBy` behaves like the sequence `self.next()`, `self.nth(step-1)`,
`self.nth(step-1)`, …, but is also free to behave like the sequence
`advance_n_and_return_first(&mut self, step)`,
`advance_n_and_return_first(&mut self, step)`, …
Which way is used may change for some iterators for performance reasons.
The second way will advance the iterator earlier and may consume more items.

`advance_n_and_return_first` is the equivalent of:

```rust
fn advance_n_and_return_first<I>(iter: &mut I, n: usize) -> Option<I::Item>
where
    I: Iterator,
{
    let next = iter.next();
    if n > 1 {
        iter.nth(n - 2);
    }
    next
}
```

## Panics

The method will panic if the given step is `0`.

## Examples

```rust
let a = [0, 1, 2, 3, 4, 5];
let mut iter = a.into_iter().step_by(2);

assert_eq!(iter.next(), Some(0));
assert_eq!(iter.next(), Some(2));
assert_eq!(iter.next(), Some(4));
assert_eq!(iter.next(), None);
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L439).
