# `Iterator`: `rev`

```rust
fn rev(self) -> Rev<Self>
where
    Self: Sized + DoubleEndedIterator,
```

Provided. Stable since 1.0.0; const is nightly-only: `const_iter`.

Reverses an iterator's direction.

Usually, iterators iterate from left to right. After using `rev()`,
an iterator will instead iterate from right to left.

This is only possible if the iterator has an end, so `rev()` only
works on [`DoubleEndedIterator`](../../double-ended-iterator-trait/double-ended-iterator-trait.md)s.

## Examples

```rust
let a = [1, 2, 3];

let mut iter = a.into_iter().rev();

assert_eq!(iter.next(), Some(3));
assert_eq!(iter.next(), Some(2));
assert_eq!(iter.next(), Some(1));

assert_eq!(iter.next(), None);
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L3449).
