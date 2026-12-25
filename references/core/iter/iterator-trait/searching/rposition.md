# `Iterator`: `rposition`

```rust
fn rposition<P>(&mut self, predicate: P) -> Option<usize>
where
    P: FnMut(Self::Item) -> bool,
    Self: Sized + ExactSizeIterator + DoubleEndedIterator,
```

Provided. Stable since 1.0.0.

Searches for an element in an iterator from the right, returning its
index.

`rposition()` takes a closure that returns `true` or `false`. It applies
this closure to each element of the iterator, starting from the end,
and if one of them returns `true`, then `rposition()` returns
[`Some(index)`](../../../option/option-enum/option-enum.md). If all of them return `false`, it returns [`None`](../../../option/option-enum/option-enum.md).

`rposition()` is short-circuiting; in other words, it will stop
processing as soon as it finds a `true`.

## Examples

Basic usage:

```rust
let a = [1, 2, 3];

assert_eq!(a.into_iter().rposition(|x| x == 3), Some(2));

assert_eq!(a.into_iter().rposition(|x| x == 5), None);
```

Stopping at the first `true`:

```rust
let a = [-1, 2, 3, 4];

let mut iter = a.into_iter();

assert_eq!(iter.rposition(|x| x >= 2), Some(3));

// we can still use `iter`, as there are more elements.
assert_eq!(iter.next(), Some(-1));
assert_eq!(iter.next_back(), Some(3));
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L3198).
