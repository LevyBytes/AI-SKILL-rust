# `Iterator`: `zip`

```rust
fn zip<U>(self, other: U) -> Zip<Self, U::IntoIter>
where
    Self: Sized,
    U: IntoIterator,
```

Provided. Stable since 1.0.0.

'Zips up' two iterators into a single iterator of pairs.

`zip()` returns a new iterator that will iterate over two other
iterators, returning a tuple where the first element comes from the
first iterator, and the second element comes from the second iterator.

In other words, it zips two iterators together, into a single one.

If either iterator returns [`None`](../../../option/option-enum/option-enum.md), [`next`](../advancing/next.md) from the zipped iterator
will return [`None`](../../../option/option-enum/option-enum.md).
If the zipped iterator has no more elements to return then each further attempt to advance
it will first try to advance the first iterator at most one time and if it still yielded an item
try to advance the second iterator at most one time.

To 'undo' the result of zipping up two iterators, see [`unzip`](../collecting/unzip.md).

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L629).
