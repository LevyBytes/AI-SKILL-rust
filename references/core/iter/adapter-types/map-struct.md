# `std::iter::Map` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Map<I, F> { /* private fields */ }
```

`std::iter::Map`, also `core::iter::Map`. Stable since 1.0.0.

An iterator that maps the values of `iter` with `f`.

This `struct` is created by the [`map`](../iterator-trait/adapting/map.md) method on [`Iterator`](../iterator-trait/iterator-trait-and-item.md). See its
documentation for more.

## Notes about side effects

The [`map`](../iterator-trait/adapting/map.md) iterator implements [`DoubleEndedIterator`](../double-ended-iterator-trait/double-ended-iterator-trait.md), meaning that
you can also [`map`](../iterator-trait/adapting/map.md) backwards:

```rust
let v: Vec<i32> = [1, 2, 3].into_iter().map(|x| x + 1).rev().collect();

assert_eq!(v, [4, 3, 2]);
```

But if your closure has state, iterating backwards may act in a way you do
not expect. Let's go through an example. First, in the forward direction:

```rust
let mut c = 0;

for pair in ['a', 'b', 'c'].into_iter()
                               .map(|letter| { c += 1; (letter, c) }) {
    println!("{pair:?}");
}
```

This will print `('a', 1), ('b', 2), ('c', 3)`.

Now consider this twist where we add a call to `rev`. This version will
print `('c', 1), ('b', 2), ('a', 3)`. Note that the letters are reversed,
but the values of the counter still go in order. This is because `map()` is
still being called lazily on each item, but we are popping items off the
back of the vector now, instead of shifting them from the front.

```rust
let mut c = 0;

for pair in ['a', 'b', 'c'].into_iter()
                               .map(|letter| { c += 1; (letter, c) })
                               .rev() {
    println!("{pair:?}");
}
```

## Trait implementations

```rust
impl<I: Clone, F: Clone> Clone for Map<I, F>
impl<I: Debug, F> Debug for Map<I, F>
impl<B, I: Iterator, F> Iterator for Map<I, F> where F: FnMut(I::Item) -> B
impl<B, I: DoubleEndedIterator, F> DoubleEndedIterator for Map<I, F> where F: FnMut(I::Item) -> B
impl<B, I: ExactSizeIterator, F> ExactSizeIterator for Map<I, F> where F: FnMut(I::Item) -> B
impl<B, I: FusedIterator, F> FusedIterator for Map<I, F> where F: FnMut(I::Item) -> B
impl<B, I, F> TrustedLen for Map<I, F> where I: TrustedLen, F: FnMut(I::Item) -> B
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/adapters/map.rs#L61).
