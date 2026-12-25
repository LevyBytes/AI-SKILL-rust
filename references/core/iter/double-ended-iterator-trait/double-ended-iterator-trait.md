# `std::iter::DoubleEndedIterator` trait

`std::iter::DoubleEndedIterator`, also `core::iter::DoubleEndedIterator`.

```rust
pub trait DoubleEndedIterator: Iterator
```

Stable since 1.0.0; const is nightly-only: `const_iter`.

An iterator able to yield elements from both ends.

Something that implements `DoubleEndedIterator` has one extra capability
over something that implements [`Iterator`](../iterator-trait/iterator-trait-and-item.md): the ability to also take
`Item`s from the back, as well as the front.

It is important to note that both back and forth work on the same range,
and do not cross: iteration is over when they meet in the middle.

In a similar fashion to the [`Iterator`](../iterator-trait/iterator-trait-and-item.md) protocol, once a
`DoubleEndedIterator` returns [`None`](../../option/option-enum/option-enum.md) from a [`next_back()`](next-back.md), calling it
again may or may not ever return [`Some`](../../option/option-enum/option-enum.md) again. [`next()`](../iterator-trait/advancing/next.md) and
[`next_back()`](next-back.md) are interchangeable for this purpose.

## Examples

Basic usage:

```rust
let numbers = vec![1, 2, 3, 4, 5, 6];

let mut iter = numbers.iter();

assert_eq!(Some(&1), iter.next());
assert_eq!(Some(&6), iter.next_back());
assert_eq!(Some(&5), iter.next_back());
assert_eq!(Some(&2), iter.next());
assert_eq!(Some(&3), iter.next());
assert_eq!(Some(&4), iter.next());
assert_eq!(None, iter.next());
assert_eq!(None, iter.next_back());
```

Source: [`double_ended.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/double_ended.rs#L44).
